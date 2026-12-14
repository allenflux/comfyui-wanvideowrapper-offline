# WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo Combine Embeds](#node-61) | `WanVideoCombineEmbeds` | 2 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Context Options](#node-62) | `WanVideoContextOptions` | 6 / 2 | `WANVIDCONTEXT` |
| [WanVideo Control Embeds](#node-63) | `WanVideoControlEmbeds` | 3 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Controlnet Apply](#node-64) | `WanVideoControlnet` | 7 / 0 | `WANVIDEOMODEL` |
| [WanVideo Controlnet Loader](#node-65) | `WanVideoControlnetLoader` | 4 / 0 | `WANVIDEOCONTROLNET` |
| [WanVideo Decode](#node-66) | `WanVideoDecode` | 7 / 1 | `IMAGE` |
| [WanVideo Diffusion Forcing Sampler](#node-67) | `WanVideoDiffusionForcingSampler` | 11 / 8 | `LATENT` |
| [WanVideo Draw WanMove Tracks](#node-68) | `WanVideoWanDrawWanMoveTracks` | 2 / 4 | `IMAGE` |
| [WanVideo EasyCache](#node-69) | `WanVideoEasyCache` | 4 / 0 | `CACHEARGS` |
| [WanVideo Empty Embeds](#node-70) | `WanVideoEmptyEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |

<a name="node-61"></a>

### WanVideo Combine Embeds

工作流标识 `WanVideoCombineEmbeds`　·　菜单 `WanVideoWrapper`

![WanVideo Combine Embeds · 接线图](art/node-061.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds_1` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `embeds_2` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-62"></a>

### WanVideo Context Options

工作流标识 `WanVideoContextOptions`　·　菜单 `WanVideoWrapper`

![WanVideo Context Options · 接线图](art/node-062.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `context_schedule` | `COMBO` | 下拉选项 |
| 必填 | `context_frames` | `INT` | 2 ～ 1000 |
| 必填 | `context_stride` | `INT` | 4 ～ 100 |
| 必填 | `context_overlap` | `INT` | 4 ～ 100 |
| 必填 | `freenoise` | `BOOLEAN` | 布尔值 |
| 必填 | `verbose` | `BOOLEAN` | 布尔值 |
| 可选 | `fuse_method` | `COMBO` | 下拉选项 |
| 可选 | `reference_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `context_options` | `WANVIDCONTEXT` | — |

<a name="node-63"></a>

### WanVideo Control Embeds

工作流标识 `WanVideoControlEmbeds`　·　菜单 `WanVideoWrapper`

![WanVideo Control Embeds · 接线图](art/node-063.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `latents` | `LATENT` | 潜空间样本 |
| 可选 | `fun_ref_image` | `LATENT` | 潜空间样本 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-64"></a>

### WanVideo Controlnet Apply

工作流标识 `WanVideoControlnet`　·　菜单 `WanVideoWrapper`

![WanVideo Controlnet Apply · 接线图](art/node-064.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 必填 | `controlnet` | `WANVIDEOCONTROLNET` | — |
| 必填 | `control_images` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `control_stride` | `INT` | 1 ～ 8 |
| 必填 | `control_start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `control_end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-65"></a>

### WanVideo Controlnet Loader

工作流标识 `WanVideoControlnetLoader`　·　菜单 `WanVideoWrapper`

![WanVideo Controlnet Loader · 接线图](art/node-065.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `base_precision` | `COMBO` | 下拉选项 |
| 必填 | `quantization` | `COMBO` | 下拉选项 |
| 必填 | `load_device` | `COMBO` | 下拉选项 |
| 输出 1 | `controlnet` | `WANVIDEOCONTROLNET` | — |

<a name="node-66"></a>

### WanVideo Decode

工作流标识 `WanVideoDecode`　·　菜单 `WanVideoWrapper`

![WanVideo Decode · 接线图](art/node-066.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `enable_vae_tiling` | `BOOLEAN` | 布尔值 |
| 必填 | `tile_x` | `INT` | 40 ～ 2048 |
| 必填 | `tile_y` | `INT` | 40 ～ 2048 |
| 必填 | `tile_stride_x` | `INT` | 32 ～ 2040 |
| 必填 | `tile_stride_y` | `INT` | 32 ～ 2040 |
| 可选 | `normalization` | `COMBO` | 下拉选项 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-67"></a>

### WanVideo Diffusion Forcing Sampler

工作流标识 `WanVideoDiffusionForcingSampler`　·　菜单 `WanVideoWrapper`

![WanVideo Diffusion Forcing Sampler · 接线图](art/node-067.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 必填 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| 必填 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `addnoise_condition` | `INT` | 0 ～ 1000 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `steps` | `INT` | 整数 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `shift` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 可选 | `samples` | `LATENT` | 潜空间样本 |
| 可选 | `prefix_samples` | `LATENT` | 潜空间样本 |
| 可选 | `denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `cache_args` | `CACHEARGS` | — |
| 可选 | `slg_args` | `SLGARGS` | — |
| 可选 | `rope_function` | `COMBO` | 下拉选项 |
| 可选 | `experimental_args` | `EXPERIMENTALARGS` | — |
| 可选 | `unianimate_poses` | `UNIANIMATE_POSE` | — |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |

<a name="node-68"></a>

### WanVideo Draw WanMove Tracks

工作流标识 `WanVideoWanDrawWanMoveTracks`　·　菜单 `WanVideoWrapper`

![WanVideo Draw WanMove Tracks · 接线图](art/node-068.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `tracks` | `TRACKS` | — |
| 可选 | `line_resolution` | `INT` | 4 ～ 64 |
| 可选 | `circle_size` | `INT` | 1 ～ 20 |
| 可选 | `opacity` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `line_width` | `INT` | 1 ～ 50 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-69"></a>

### WanVideo EasyCache

工作流标识 `WanVideoEasyCache`　·　菜单 `WanVideoWrapper`

![WanVideo EasyCache · 接线图](art/node-069.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `easycache_thresh` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `start_step` | `INT` | 0 ～ 9999 |
| 必填 | `end_step` | `INT` | -1 ～ 9999 |
| 必填 | `cache_device` | `COMBO` | 下拉选项 |
| 输出 1 | `cache_args` | `CACHEARGS` | — |

<a name="node-70"></a>

### WanVideo Empty Embeds

工作流标识 `WanVideoEmptyEmbeds`　·　菜单 `WanVideoWrapper`

![WanVideo Empty Embeds · 接线图](art/node-070.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 8096 |
| 必填 | `height` | `INT` | 64 ～ 8096 |
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 可选 | `control_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 可选 | `extra_latents` | `LATENT` | 潜空间样本 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
