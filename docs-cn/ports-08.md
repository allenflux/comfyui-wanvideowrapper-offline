# WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo Encode](#node-71) | `WanVideoEncode` | 7 / 3 | `LATENT` |
| [WanVideo Encode Latent Batch](#node-72) | `WanVideoEncodeLatentBatch` | 7 / 0 | `LATENT` |
| [WanVideo Enhance-A-Video](#node-73) | `WanVideoEnhanceAVideo` | 3 / 0 | `FETAARGS` |
| [WanVideo Experimental Args](#node-74) | `WanVideoExperimentalArgs` | 14 / 0 | `EXPERIMENTALARGS` |
| [WanVideo Extra Model Select](#node-75) | `WanVideoExtraModelSelect` | 1 / 1 | `VACEPATH` |
| [WanVideo FlashVSR Decoder Loader](#node-76) | `WanVideoFlashVSRDecoderLoader` | 1 / 1 | `WANVAE` |
| [WanVideo Free Init Args](#node-77) | `WanVideoFreeInitArgs` | 5 / 0 | `FREEINITARGS` |
| [WanVideo FunCamera Embeds](#node-78) | `WanVideoFunCameraEmbeds` | 6 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Image Resize To Closest](#node-79) | `WanVideoImageResizeToClosest` | 4 / 0 | `IMAGE` · `INT` |
| [WanVideo ImageClip Encode (Deprecated)](#node-80) | `WanVideoImageClipEncode` | 6 / 5 | `WANVIDIMAGE_EMBEDS` |

<a name="node-71"></a>

### WanVideo Encode

工作流标识 `WanVideoEncode`　·　菜单 `WanVideoWrapper`

![WanVideo Encode · 接线图](art/node-071.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `enable_vae_tiling` | `BOOLEAN` | 布尔值 |
| 必填 | `tile_x` | `INT` | 64 ～ 2048 |
| 必填 | `tile_y` | `INT` | 64 ～ 2048 |
| 必填 | `tile_stride_x` | `INT` | 32 ～ 2048 |
| 必填 | `tile_stride_y` | `INT` | 32 ～ 2048 |
| 可选 | `noise_aug_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `latent_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |

<a name="node-72"></a>

### WanVideo Encode Latent Batch

工作流标识 `WanVideoEncodeLatentBatch`　·　菜单 `WanVideoWrapper`

![WanVideo Encode Latent Batch · 接线图](art/node-072.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `enable_vae_tiling` | `BOOLEAN` | 布尔值 |
| 必填 | `tile_x` | `INT` | 64 ～ 2048 |
| 必填 | `tile_y` | `INT` | 64 ～ 2048 |
| 必填 | `tile_stride_x` | `INT` | 32 ～ 2048 |
| 必填 | `tile_stride_y` | `INT` | 32 ～ 2048 |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |

<a name="node-73"></a>

### WanVideo Enhance-A-Video

工作流标识 `WanVideoEnhanceAVideo`　·　菜单 `WanVideoWrapper`

![WanVideo Enhance-A-Video · 接线图](art/node-073.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight` | `FLOAT` | 0 ～ 100 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `feta_args` | `FETAARGS` | — |

<a name="node-74"></a>

### WanVideo Experimental Args

工作流标识 `WanVideoExperimentalArgs`　·　菜单 `WanVideoWrapper`

![WanVideo Experimental Args · 接线图](art/node-074.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video_attention_split_steps` | `STRING` | 文本 |
| 必填 | `cfg_zero_star` | `BOOLEAN` | 布尔值 |
| 必填 | `use_zero_init` | `BOOLEAN` | 布尔值 |
| 必填 | `zero_star_steps` | `INT` | 整数 |
| 必填 | `use_fresca` | `BOOLEAN` | 布尔值 |
| 必填 | `fresca_scale_low` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `fresca_scale_high` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `fresca_freq_cutoff` | `INT` | 0 ～ 10000 |
| 必填 | `use_tcfg` | `BOOLEAN` | 布尔值 |
| 必填 | `raag_alpha` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `bidirectional_sampling` | `BOOLEAN` | 布尔值 |
| 必填 | `temporal_score_rescaling` | `BOOLEAN` | 布尔值 |
| 必填 | `tsr_k` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `tsr_sigma` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `exp_args` | `EXPERIMENTALARGS` | — |

<a name="node-75"></a>

### WanVideo Extra Model Select

工作流标识 `WanVideoExtraModelSelect`　·　菜单 `WanVideoWrapper`

![WanVideo Extra Model Select · 接线图](art/node-075.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `extra_model` | `COMBO` | 下拉选项 |
| 可选 | `prev_model` | `VACEPATH` | — |
| 输出 1 | `extra_model` | `VACEPATH` | — |

<a name="node-76"></a>

### WanVideo FlashVSR Decoder Loader

工作流标识 `WanVideoFlashVSRDecoderLoader`　·　菜单 `WanVideoWrapper`

![WanVideo FlashVSR Decoder Loader · 接线图](art/node-076.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 可选 | `precision` | `COMBO` | `fp16` / `fp32` / `bf16` |
| 输出 1 | `vae` | `WANVAE` | — |

<a name="node-77"></a>

### WanVideo Free Init Args

工作流标识 `WanVideoFreeInitArgs`　·　菜单 `WanVideoWrapper`

![WanVideo Free Init Args · 接线图](art/node-077.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `freeinit_num_iters` | `INT` | 1 ～ 10 |
| 必填 | `freeinit_method` | `COMBO` | 下拉选项 |
| 必填 | `freeinit_n` | `INT` | 1 ～ 10 |
| 必填 | `freeinit_d_s` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `freeinit_d_t` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `freeinit_args` | `FREEINITARGS` | — |

<a name="node-78"></a>

### WanVideo FunCamera Embeds

工作流标识 `WanVideoFunCameraEmbeds`　·　菜单 `WanVideoWrapper`

![WanVideo FunCamera Embeds · 接线图](art/node-078.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `poses` | `CAMERACTRL_POSES` | — |
| 必填 | `width` | `INT` | 64 ～ 2048 |
| 必填 | `height` | `INT` | 64 ～ 29048 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-79"></a>

### WanVideo Image Resize To Closest

工作流标识 `WanVideoImageResizeToClosest`　·　菜单 `WanVideoWrapper`

![WanVideo Image Resize To Closest · 接线图](art/node-079.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `generation_width` | `INT` | 64 ～ 8096 |
| 必填 | `generation_height` | `INT` | 64 ～ 8096 |
| 必填 | `aspect_ratio_preservation` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |

<a name="node-80"></a>

### WanVideo ImageClip Encode (Deprecated)

工作流标识 `WanVideoImageClipEncode`　·　菜单 `WanVideoWrapper`

![WanVideo ImageClip Encode (Deprecated) · 接线图](art/node-080.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_vision` | `CLIP_VISION` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `generation_width` | `INT` | 64 ～ 8096 |
| 必填 | `generation_height` | `INT` | 64 ～ 8096 |
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 可选 | `force_offload` | `BOOLEAN` | 布尔值 |
| 可选 | `noise_aug_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `latent_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `clip_embed_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `adjust_resolution` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
