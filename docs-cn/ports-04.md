# ComfyUI-WanVideoWrapper · 接线图册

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

```mermaid
flowchart LR
    N["Wan Video Prompt Extender Select"]
    A["model · COMBO<br/>max_new_tokens · INT<br/>system_prompt · COMBO"] -->|必填| N
    B["custom_system_prompt · STRING<br/>seed · INT"] -->|可选| N
    N -->|输出| Z["extender_args · WANVIDEOPROMPTEXTENDER_ARGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["WanMove Native"]
    A["positive · CONDITIONING<br/>track_coords · STRING"] -->|必填| N
    B["track_mask · MASK"] -->|可选| N
    N -->|输出| Z["positive · CONDITIONING<br/>tracks · TRACKS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["WanVideo Add Bindweave Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>reference_latents · LATENT"] -->|必填| N
    B["ref_masks · MASK<br/>qwenvl_embeds_pos · QWENVL_EMBEDS<br/>qwenvl_embeds_neg · QWENVL_EMBEDS"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS<br/>image_embed_preview · LATENT<br/>mask_preview · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["WanVideo Add Control Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>start_percent · FLOAT<br/>end_percent · FLOAT"] -->|必填| N
    B["latents · LATENT<br/>fun_ref_image · LATENT"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["WanVideo Add Dual Control Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>vae · WANVAE<br/>strength · FLOAT<br/>start_percent · FLOAT<br/>另有 2 项"] -->|必填| N
    B["dense · IMAGE<br/>sparse · IMAGE<br/>prev_images · IMAGE"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["WanVideo Add Extra Latent"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>extra_latents · LATENT<br/>latent_index · INT"] -->|必填| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `extra_latents` | `LATENT` | 潜空间样本 |
| 必填 | `latent_index` | `INT` | -1000 ～ 1000 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-37"></a>

### WanVideo Add FlashVSR Input

工作流标识 `WanVideoAddFlashVSRInput`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add FlashVSR Input"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>images · IMAGE<br/>strength · FLOAT"] -->|必填| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 2.0 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-38"></a>

### WanVideo Add LucyEdit Latents

工作流标识 `WanVideoAddLucyEditLatents`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add LucyEdit Latents"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>extra_latents · LATENT"] -->|必填| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `extra_latents` | `LATENT` | 潜空间样本 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-39"></a>

### WanVideo Add Lynx Embeds

工作流标识 `WanVideoAddLynxEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add Lynx Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>ip_scale · FLOAT<br/>ref_scale · FLOAT<br/>lynx_cfg_scale · FLOAT<br/>另有 2 项"] -->|必填| N
    B["vae · WANVAE<br/>lynx_ip_embeds · LYNXIP<br/>ref_image · IMAGE<br/>ref_text_embed · WANVIDEOTEXTEMBEDS<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["WanVideo Add OneToAll Extend Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>prev_latents · LATENT<br/>window_size · INT<br/>overlap · INT<br/>另有 2 项"] -->|必填| N
    B["pose_images · IMAGE"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS<br/>pose_slice · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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
