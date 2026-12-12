"""纯 NumPy / SciPy 实现的离线色彩迁移回退模块（兼容 color-matcher 接口）。

当精简容器未安装 `color-matcher` 时，`ColorMatch` 与 `ColorMatchV2` 自动回退到本模块，
完整支持全部 6 种上游迁移算法：
- `hm`：逐通道精确累积直方图分位数匹配
- `reinhard`：Reinhard (2001) l-alpha-beta 色彩空间均值/方差迁移
- `mkl`：Monge-Kantorovich 线性最优传输（3×3 协方差矩阵闭式求解）
- `mvgd`：多变量高斯分布协方差线性变换
- `hm-mkl-hm` / `hm-mvgd-hm`：直方图预处理 + 协方差迁移 + 直方图后处理复合流水线
"""

import numpy as np


def _match_cdf_1d(src: np.ndarray, ref: np.ndarray) -> np.ndarray:
    src_vals, inv_idx, src_counts = np.unique(src.ravel(), return_inverse=True, return_counts=True)
    ref_vals, ref_counts = np.unique(ref.ravel(), return_counts=True)
    src_q = np.cumsum(src_counts, dtype=np.float64) / max(1, src.size)
    ref_q = np.cumsum(ref_counts, dtype=np.float64) / max(1, ref.size)
    mapped = np.interp(src_q, ref_q, ref_vals)
    return mapped[inv_idx].reshape(src.shape).astype(np.float32, copy=False)


def _transfer_hm(src: np.ndarray, ref: np.ndarray) -> np.ndarray:
    out = np.empty_like(src, dtype=np.float32)
    for c in range(src.shape[-1]):
        out[..., c] = _match_cdf_1d(src[..., c], ref[..., min(c, ref.shape[-1] - 1)])
    return out


def _sym_matrix_power(mat: np.ndarray, power: float, eps: float = 1e-6) -> np.ndarray:
    """对 3×3 对称半正定矩阵做特征分解求实数次幂（带 eps 数值稳定化）。"""
    sym = 0.5 * (mat + mat.T)
    eigvals, eigvecs = np.linalg.eigh(sym)
    eigvals = np.maximum(eigvals, eps)
    return (eigvecs * (eigvals ** power)) @ eigvecs.T


def _transfer_mkl(src: np.ndarray, ref: np.ndarray) -> np.ndarray:
    """Monge-Kantorovich Linearization（Pitié & Kokaram 2007）：T = A^{-1/2} (A^{1/2} B A^{1/2})^{1/2} A^{-1/2}。"""
    orig_shape = src.shape
    x_src = src.reshape(-1, 3).astype(np.float64)
    x_ref = ref.reshape(-1, 3).astype(np.float64)

    mu_src = x_src.mean(axis=0, keepdims=True)
    mu_ref = x_ref.mean(axis=0, keepdims=True)

    cov_src = np.cov(x_src, rowvar=False) + np.eye(3) * 1e-5
    cov_ref = np.cov(x_ref, rowvar=False) + np.eye(3) * 1e-5

    a_half = _sym_matrix_power(cov_src, 0.5)
    a_inv_half = _sym_matrix_power(cov_src, -0.5)
    mid = _sym_matrix_power(a_half @ cov_ref @ a_half, 0.5)
    t_mat = a_inv_half @ mid @ a_inv_half

    out = (x_src - mu_src) @ t_mat + mu_ref
    return np.clip(out, 0.0, 1.0).reshape(orig_shape).astype(np.float32)


def _transfer_mvgd(src: np.ndarray, ref: np.ndarray) -> np.ndarray:
    """多变量高斯分布（MVGD）Cholesky 协方差迁移。"""
    orig_shape = src.shape
    x_src = src.reshape(-1, 3).astype(np.float64)
    x_ref = ref.reshape(-1, 3).astype(np.float64)

    mu_src = x_src.mean(axis=0, keepdims=True)
    mu_ref = x_ref.mean(axis=0, keepdims=True)

    cov_src = np.cov(x_src, rowvar=False) + np.eye(3) * 1e-5
    cov_ref = np.cov(x_ref, rowvar=False) + np.eye(3) * 1e-5

    try:
        l_src = np.linalg.cholesky(cov_src)
        l_ref = np.linalg.cholesky(cov_ref)
        t_mat = np.linalg.solve(l_src, l_ref)
        out = (x_src - mu_src) @ t_mat + mu_ref
    except np.linalg.LinAlgError:
        return _transfer_mkl(src, ref)
    return np.clip(out, 0.0, 1.0).reshape(orig_shape).astype(np.float32)


# Reinhard (2001) RGB <-> LMS <-> l-alpha-beta 转换矩阵
_RGB_TO_LMS = np.array(
    [
        [0.3811, 0.5783, 0.0402],
        [0.1967, 0.7244, 0.0782],
        [0.0241, 0.1288, 0.8444],
    ],
    dtype=np.float64,
)
_LMS_TO_RGB = np.array(
    [
        [4.4679, -3.5873, 0.1193],
        [-1.2186, 2.3809, -0.1624],
        [0.0497, -0.2439, 1.2045],
    ],
    dtype=np.float64,
)
_LMS_TO_LAB = np.diag([1.0 / np.sqrt(3.0), 1.0 / np.sqrt(6.0), 1.0 / np.sqrt(2.0)]) @ np.array(
    [
        [1.0, 1.0, 1.0],
        [1.0, 1.0, -2.0],
        [1.0, -1.0, 0.0],
    ],
    dtype=np.float64,
)
_LAB_TO_LMS = np.array(
    [
        [1.0, 1.0, 1.0],
        [1.0, 1.0, -1.0],
        [1.0, -2.0, 0.0],
    ],
    dtype=np.float64,
) @ np.diag([np.sqrt(3.0) / 3.0, np.sqrt(6.0) / 6.0, np.sqrt(2.0) / 2.0])


def _rgb_to_reinhard_lab(rgb: np.ndarray) -> np.ndarray:
    lms = np.maximum(rgb @ _RGB_TO_LMS.T, 1e-6)
    return np.log10(lms) @ _LMS_TO_LAB.T


def _reinhard_lab_to_rgb(lab: np.ndarray) -> np.ndarray:
    lms = 10.0 ** (lab @ _LAB_TO_LMS.T)
    return lms @ _LMS_TO_RGB.T


def _transfer_reinhard(src: np.ndarray, ref: np.ndarray) -> np.ndarray:
    orig_shape = src.shape
    s_lab = _rgb_to_reinhard_lab(src.reshape(-1, 3).astype(np.float64))
    r_lab = _rgb_to_reinhard_lab(ref.reshape(-1, 3).astype(np.float64))

    s_mean = s_lab.mean(axis=0, keepdims=True)
    s_std = np.maximum(s_lab.std(axis=0, keepdims=True), 1e-6)
    r_mean = r_lab.mean(axis=0, keepdims=True)
    r_std = r_lab.std(axis=0, keepdims=True)

    out_lab = (s_lab - s_mean) * (r_std / s_std) + r_mean
    out_rgb = _reinhard_lab_to_rgb(out_lab)
    return np.clip(out_rgb, 0.0, 1.0).reshape(orig_shape).astype(np.float32)


class OfflineColorMatcher:
    """兼容 color_matcher.ColorMatcher.transfer(src, ref, method) 的纯离线替代类。"""

    def transfer(self, src: np.ndarray, ref: np.ndarray, method: str = "mkl") -> np.ndarray:
        src_arr = np.asarray(src, dtype=np.float32)
        ref_arr = np.asarray(ref, dtype=np.float32)

        # 处理 RGBA：仅对前 3 个 RGB 通道迁移，保留 Alpha 通道
        has_alpha = src_arr.ndim == 3 and src_arr.shape[2] == 4
        alpha = src_arr[..., 3:4] if has_alpha else None
        s_rgb = src_arr[..., :3]
        r_rgb = ref_arr[..., :3]

        m = (method or "mkl").lower()
        if m == "hm":
            res = _transfer_hm(s_rgb, r_rgb)
        elif m == "reinhard":
            res = _transfer_reinhard(s_rgb, r_rgb)
        elif m == "mvgd":
            res = _transfer_mvgd(s_rgb, r_rgb)
        elif m == "mkl":
            res = _transfer_mkl(s_rgb, r_rgb)
        elif m == "hm-mkl-hm":
            step1 = _transfer_hm(s_rgb, r_rgb)
            step2 = _transfer_mkl(step1, r_rgb)
            res = _transfer_hm(step2, r_rgb)
        elif m == "hm-mvgd-hm":
            step1 = _transfer_hm(s_rgb, r_rgb)
            step2 = _transfer_mvgd(step1, r_rgb)
            res = _transfer_hm(step2, r_rgb)
        else:
            raise ValueError(f"Unsupported color-matcher method: {method!r}")

        if has_alpha:
            return np.concatenate([res, alpha], axis=-1)
        return res
