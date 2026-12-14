# WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Wan Video Prompt Extender Select](#node-31) | `WanVideoPromptExtenderSelect` | 3 / 2 | `WANVIDEOPROMPTEXTENDER_ARGS` |
| [WanMove Native](#node-32) | `WanMove_native` | 2 / 1 | `CONDITIONING` · `TRACKS` |
| [WanVideo Add Bindweave Embeds](#node-33) | `WanVideoAddBindweaveEmbeds` | 2 / 3 | `WANVIDIMAGE_EMBEDS` · `LATENT` · `MASK` |
| [WanVideo Add Control Embeds](#node-34) | `WanVideoAddControlEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Dual Control Embeds](#node-35) | `WanVideoAddDualControlEmbeds` | 6 / 3 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Extra Latent](#node-36) | `WanVideoAddExtraLatent` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add FlashVSR Input](#node-37) | `WanVideoAddFlashVSRInput` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add LucyEdit Latents](#node-38) | `WanVideoAddLucyEditLatents` | 2 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Lynx Embeds](#node-39) | `WanVideoAddLynxEmbeds` | 6 / 5 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add OneToAll Extend Embeds](#node-40) | `WanVideoAddOneToAllExtendEmbeds` | 6 / 1 | `WANVIDIMAGE_EMBEDS` · `IMAGE` |

<a name="node-31"></a>

### Wan Video Prompt Extender Select

工作流标识 `WanVideoPromptExtenderSelect`　·　菜单 `WanVideoWrapper`

![Wan Video Prompt Extender Select · 接线图](art/node-031.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `max_new_tokens` | `INT` | 1 ～ 2048 |
| 必填 | `system_prompt` | `COMBO` | 下拉选项 |
| 可选 | `custom_system_prompt` | `STRING` | 接线输入 |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `extender_args` | `WANVIDEOPROMPTEXTENDER_ARGS` | — |

<a name="node-32"></a>

### WanMove Native

工作流标识 `WanMove_native`　·　菜单 `WanVideoWrapper`

![WanMove Native · 接线图](art/node-032.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `track_coords` | `STRING` | 接线输入 |
| 可选 | `track_mask` | `MASK` | 遮罩 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `tracks` | `TRACKS` | — |

<a name="node-33"></a>

### WanVideo Add Bindweave Embeds

工作流标识 `WanVideoAddBindweaveEmbeds`　·　菜单 `WanVideoWrapper`

![WanVideo Add Bindweave Embeds · 接线图](art/node-033.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `reference_latents` | `LATENT` | 潜空间样本 |
| 可选 | `ref_masks` | `MASK` | 遮罩 |
| 可选 | `qwenvl_embeds_pos` | `QWENVL_EMBEDS` | — |
| 可选 | `qwenvl_embeds_neg` | `QWENVL_EMBEDS` | — |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 2 | `image_embed_preview` | `LATENT` | 潜空间样本 |
| 输出 3 | `mask_preview` | `MASK` | 遮罩 |

<a name="node-34"></a>

### WanVideo Add Control Embeds

工作流标识 `WanVideoAddControlEmbeds`　·　菜单 `WanVideoWrapper`

![WanVideo Add Control Embeds · 接线图](art/node-034.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `latents` | `LATENT` | 潜空间样本 |
| 可选 | `fun_ref_image` | `LATENT` | 潜空间样本 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-35"></a>

### WanVideo Add Dual Control Embeds

工作流标识 `WanVideoAddDualControlEmbeds`　·　菜单 `WanVideoWrapper`

![WanVideo Add Dual Control Embeds · 接线图](art/node-035.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `first_frame_noise_level` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `dense` | `IMAGE` | 图像批次 |
| 可选 | `sparse` | `IMAGE` | 图像批次 |
| 可选 | `prev_images` | `IMAGE` | 图像批次 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-36"></a>

### WanVideo Add Extra Latent

工作流标识 `WanVideoAddExtraLatent`　·　菜单 `WanVideoWrapper`

![WanVideo Add Extra Latent · 接线图](art/node-036.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `extra_latents` | `LATENT` | 潜空间样本 |
| 必填 | `latent_index` | `INT` | -1000 ～ 1000 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-37"></a>

### WanVideo Add FlashVSR Input

工作流标识 `WanVideoAddFlashVSRInput`　·　菜单 `WanVideoWrapper`

![WanVideo Add FlashVSR Input · 接线图](art/node-037.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 2.0 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-38"></a>

### WanVideo Add LucyEdit Latents

工作流标识 `WanVideoAddLucyEditLatents`　·　菜单 `WanVideoWrapper`

![WanVideo Add LucyEdit Latents · 接线图](art/node-038.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `extra_latents` | `LATENT` | 潜空间样本 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-39"></a>

### WanVideo Add Lynx Embeds

工作流标识 `WanVideoAddLynxEmbeds`　·　菜单 `WanVideoWrapper`

![WanVideo Add Lynx Embeds · 接线图](art/node-039.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `ip_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `ref_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `lynx_cfg_scale` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `vae` | `WANVAE` | — |
| 可选 | `lynx_ip_embeds` | `LYNXIP` | — |
| 可选 | `ref_image` | `IMAGE` | 图像批次 |
| 可选 | `ref_text_embed` | `WANVIDEOTEXTEMBEDS` | — |
| 可选 | `ref_blocks_to_use` | `STRING` | 接线输入 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-40"></a>

### WanVideo Add OneToAll Extend Embeds

工作流标识 `WanVideoAddOneToAllExtendEmbeds`　·　菜单 `WanVideoWrapper`

![WanVideo Add OneToAll Extend Embeds · 接线图](art/node-040.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `prev_latents` | `LATENT` | 潜空间样本 |
| 必填 | `window_size` | `INT` | 1 ～ 256 |
| 必填 | `overlap` | `INT` | 0 ～ 64 |
| 必填 | `frames_processed` | `INT` | 0 ～ 10000 |
| 必填 | `if_not_enough_frames` | `COMBO` | 下拉选项 |
| 可选 | `pose_images` | `IMAGE` | 图像批次 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 2 | `pose_slice` | `IMAGE` | 图像批次 |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
