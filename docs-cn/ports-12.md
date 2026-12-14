# ComfyUI-WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo Set Radial Attention](#node-111) | `WanVideoSetRadialAttention` | 7 / 0 | `WANVIDEOMODEL` |
| [WanVideo Sigma To Step](#node-112) | `WanVideoSigmaToStep` | 1 / 0 | `INT` |
| [WanVideo SLG](#node-113) | `WanVideoSLG` | 3 / 0 | `SLGARGS` |
| [WanVideo SVIPro Embeds](#node-114) | `WanVideoSVIProEmbeds` | 2 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo T5 Text Encoder Loader](#node-115) | `LoadWanVideoT5TextEncoder` | 2 / 2 | `WANTEXTENCODER` |
| [WanVideo TeaCache](#node-116) | `WanVideoTeaCache` | 5 / 1 | `CACHEARGS` |
| [WanVideo TextEmbed Bridge](#node-117) | `WanVideoTextEmbedBridge` | 1 / 1 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo TextEncode](#node-118) | `WanVideoTextEncode` | 2 / 5 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo TextEncode Cached](#node-119) | `WanVideoTextEncodeCached` | 7 / 1 | `WANVIDEOTEXTEMBEDS` · `STRING` |
| [WanVideo TextEncodeSingle](#node-120) | `WanVideoTextEncodeSingle` | 1 / 5 | `WANVIDEOTEXTEMBEDS` |

<a name="node-111"></a>

### WanVideo Set Radial Attention

工作流标识 `WanVideoSetRadialAttention`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Set Radial Attention"]
    A["model · WANVIDEOMODEL<br/>dense_attention_mode · COMBO<br/>dense_blocks · INT<br/>dense_vace_blocks · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["model · WANVIDEOMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 必填 | `dense_attention_mode` | `COMBO` | 下拉选项 |
| 必填 | `dense_blocks` | `INT` | 0 ～ 40 |
| 必填 | `dense_vace_blocks` | `INT` | 0 ～ 15 |
| 必填 | `dense_timesteps` | `INT` | 0 ～ 100 |
| 必填 | `decay_factor` | `FLOAT` | 0 ～ 1 |
| 必填 | `block_size` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-112"></a>

### WanVideo Sigma To Step

工作流标识 `WanVideoSigmaToStep`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Sigma To Step"]
    A["sigma · FLOAT"] -->|必填| N
    N -->|输出| Z["step · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigma` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `step` | `INT` | 整数 |

<a name="node-113"></a>

### WanVideo SLG

工作流标识 `WanVideoSLG`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo SLG"]
    A["blocks · STRING<br/>start_percent · FLOAT<br/>end_percent · FLOAT"] -->|必填| N
    N -->|输出| Z["slg_args · SLGARGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `blocks` | `STRING` | 文本 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `slg_args` | `SLGARGS` | — |

<a name="node-114"></a>

### WanVideo SVIPro Embeds

工作流标识 `WanVideoSVIProEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo SVIPro Embeds"]
    A["anchor_samples · LATENT<br/>num_frames · INT"] -->|必填| N
    B["prev_samples · LATENT<br/>motion_latent_count · INT"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anchor_samples` | `LATENT` | 潜空间样本 |
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 可选 | `prev_samples` | `LATENT` | 潜空间样本 |
| 可选 | `motion_latent_count` | `INT` | 0 ～ 100 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-115"></a>

### WanVideo T5 Text Encoder Loader

工作流标识 `LoadWanVideoT5TextEncoder`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo T5 Text Encoder Loader"]
    A["model_name · COMBO<br/>precision · COMBO"] -->|必填| N
    B["load_device · COMBO<br/>quantization · COMBO"] -->|可选| N
    N -->|输出| Z["wan_t5_model · WANTEXTENCODER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | `fp32` / `bf16` |
| 可选 | `load_device` | `COMBO` | 下拉选项 |
| 可选 | `quantization` | `COMBO` | 下拉选项 |
| 输出 1 | `wan_t5_model` | `WANTEXTENCODER` | — |

<a name="node-116"></a>

### WanVideo TeaCache

工作流标识 `WanVideoTeaCache`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo TeaCache"]
    A["rel_l1_thresh · FLOAT<br/>start_step · INT<br/>end_step · INT<br/>cache_device · COMBO<br/>另有 1 项"] -->|必填| N
    B["mode · COMBO"] -->|可选| N
    N -->|输出| Z["cache_args · CACHEARGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `rel_l1_thresh` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `start_step` | `INT` | 0 ～ 9999 |
| 必填 | `end_step` | `INT` | -1 ～ 9999 |
| 必填 | `cache_device` | `COMBO` | 下拉选项 |
| 必填 | `use_coefficients` | `BOOLEAN` | 布尔值 |
| 可选 | `mode` | `COMBO` | `e` / `e0` |
| 输出 1 | `cache_args` | `CACHEARGS` | — |

<a name="node-117"></a>

### WanVideo TextEmbed Bridge

工作流标识 `WanVideoTextEmbedBridge`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo TextEmbed Bridge"]
    A["positive · CONDITIONING"] -->|必填| N
    B["negative · CONDITIONING"] -->|可选| N
    N -->|输出| Z["text_embeds · WANVIDEOTEXTEMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |

<a name="node-118"></a>

### WanVideo TextEncode

工作流标识 `WanVideoTextEncode`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo TextEncode"]
    A["positive_prompt · STRING<br/>negative_prompt · STRING"] -->|必填| N
    B["t5 · WANTEXTENCODER<br/>force_offload · BOOLEAN<br/>model_to_offload · WANVIDEOMODEL<br/>use_disk_cache · BOOLEAN<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["text_embeds · WANVIDEOTEXTEMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive_prompt` | `STRING` | 文本 |
| 必填 | `negative_prompt` | `STRING` | 文本 |
| 可选 | `t5` | `WANTEXTENCODER` | — |
| 可选 | `force_offload` | `BOOLEAN` | 布尔值 |
| 可选 | `model_to_offload` | `WANVIDEOMODEL` | — |
| 可选 | `use_disk_cache` | `BOOLEAN` | 布尔值 |
| 可选 | `device` | `COMBO` | `gpu` / `cpu` |
| 输出 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |

<a name="node-119"></a>

### WanVideo TextEncode Cached

工作流标识 `WanVideoTextEncodeCached`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo TextEncode Cached"]
    A["model_name · COMBO<br/>precision · COMBO<br/>positive_prompt · STRING<br/>negative_prompt · STRING<br/>另有 3 项"] -->|必填| N
    B["extender_args · WANVIDEOPROMPTEXTENDER_ARGS"] -->|可选| N
    N -->|输出| Z["text_embeds · WANVIDEOTEXTEMBEDS<br/>negative_text_embeds · WANVIDEOTEXTEMBEDS<br/>positive_prompt · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | `fp32` / `bf16` |
| 必填 | `positive_prompt` | `STRING` | 文本 |
| 必填 | `negative_prompt` | `STRING` | 文本 |
| 必填 | `quantization` | `COMBO` | 下拉选项 |
| 必填 | `use_disk_cache` | `BOOLEAN` | 布尔值 |
| 必填 | `device` | `COMBO` | `gpu` / `cpu` |
| 可选 | `extender_args` | `WANVIDEOPROMPTEXTENDER_ARGS` | — |
| 输出 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| 输出 2 | `negative_text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| 输出 3 | `positive_prompt` | `STRING` | 文本 |

<a name="node-120"></a>

### WanVideo TextEncodeSingle

工作流标识 `WanVideoTextEncodeSingle`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo TextEncodeSingle"]
    A["prompt · STRING"] -->|必填| N
    B["t5 · WANTEXTENCODER<br/>force_offload · BOOLEAN<br/>model_to_offload · WANVIDEOMODEL<br/>use_disk_cache · BOOLEAN<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["text_embeds · WANVIDEOTEXTEMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 可选 | `t5` | `WANTEXTENCODER` | — |
| 可选 | `force_offload` | `BOOLEAN` | 布尔值 |
| 可选 | `model_to_offload` | `WANVIDEOMODEL` | — |
| 可选 | `use_disk_cache` | `BOOLEAN` | 布尔值 |
| 可选 | `device` | `COMBO` | `gpu` / `cpu` |
| 输出 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)
