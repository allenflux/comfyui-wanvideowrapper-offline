# ComfyUI-WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo Tiny VAE Loader](#node-121) | `WanVideoTinyVAELoader` | 1 / 2 | `WANVAE` |
| [WanVideo Torch Compile Settings](#node-122) | `WanVideoTorchCompileSettings` | 6 / 3 | `WANCOMPILEARGS` |
| [WanVideo UltraVico Settings](#node-123) | `WanVideoUltraVicoSettings` | 2 / 0 | `WANVIDEOMODEL` |
| [WanVideo Uni3C Controlnet Loader](#node-124) | `WanVideoUni3C_ControlnetLoader` | 5 / 1 | `WANVIDEOCONTROLNET` |
| [WanVideo Uni3C Embeds](#node-125) | `WanVideoUni3C_embeds` | 4 / 3 | `UNI3C_EMBEDS` |
| [WanVideo UniAnimate DWPose Detector](#node-126) | `WanVideoUniAnimateDWPoseDetector` | 11 / 1 | `IMAGE` |
| [WanVideo UniAnimate Pose Input](#node-127) | `WanVideoUniAnimatePoseInput` | 4 / 1 | `UNIANIMATE_POSE` |
| [WanVideo UniLumos Embeds](#node-128) | `WanVideoUniLumosEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo VACE Encode](#node-129) | `WanVideoVACEEncode` | 7 / 5 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo VACE Module Select](#node-130) | `WanVideoVACEModelSelect` | 1 / 0 | `VACEPATH` |

<a name="node-121"></a>

### WanVideo Tiny VAE Loader

工作流标识 `WanVideoTinyVAELoader`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Tiny VAE Loader"]
    A["model_name · COMBO"] -->|必填| N
    B["precision · COMBO<br/>parallel · BOOLEAN"] -->|可选| N
    N -->|输出| Z["vae · WANVAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 可选 | `precision` | `COMBO` | `fp16` / `fp32` / `bf16` |
| 可选 | `parallel` | `BOOLEAN` | 布尔值 |
| 输出 1 | `vae` | `WANVAE` | — |

<a name="node-122"></a>

### WanVideo Torch Compile Settings

工作流标识 `WanVideoTorchCompileSettings`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Torch Compile Settings"]
    A["backend · COMBO<br/>fullgraph · BOOLEAN<br/>mode · COMBO<br/>dynamic · BOOLEAN<br/>另有 2 项"] -->|必填| N
    B["dynamo_recompile_limit · INT<br/>force_parameter_static_shapes · BOOLEAN<br/>allow_unmerged_lora_compile · BOOLEAN"] -->|可选| N
    N -->|输出| Z["torch_compile_args · WANCOMPILEARGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `dynamic` | `BOOLEAN` | 布尔值 |
| 必填 | `dynamo_cache_size_limit` | `INT` | 0 ～ 1024 |
| 必填 | `compile_transformer_blocks_only` | `BOOLEAN` | 布尔值 |
| 可选 | `dynamo_recompile_limit` | `INT` | 0 ～ 1024 |
| 可选 | `force_parameter_static_shapes` | `BOOLEAN` | 布尔值 |
| 可选 | `allow_unmerged_lora_compile` | `BOOLEAN` | 布尔值 |
| 输出 1 | `torch_compile_args` | `WANCOMPILEARGS` | — |

<a name="node-123"></a>

### WanVideo UltraVico Settings

工作流标识 `WanVideoUltraVicoSettings`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo UltraVico Settings"]
    A["model · WANVIDEOMODEL<br/>alpha · FLOAT"] -->|必填| N
    N -->|输出| Z["model · WANVIDEOMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 必填 | `alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-124"></a>

### WanVideo Uni3C Controlnet Loader

工作流标识 `WanVideoUni3C_ControlnetLoader`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Uni3C Controlnet Loader"]
    A["model · COMBO<br/>base_precision · COMBO<br/>quantization · COMBO<br/>load_device · COMBO<br/>另有 1 项"] -->|必填| N
    B["compile_args · WANCOMPILEARGS"] -->|可选| N
    N -->|输出| Z["controlnet · WANVIDEOCONTROLNET"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `base_precision` | `COMBO` | 下拉选项 |
| 必填 | `quantization` | `COMBO` | 下拉选项 |
| 必填 | `load_device` | `COMBO` | 下拉选项 |
| 必填 | `attention_mode` | `COMBO` | 下拉选项 |
| 可选 | `compile_args` | `WANCOMPILEARGS` | — |
| 输出 1 | `controlnet` | `WANVIDEOCONTROLNET` | — |

<a name="node-125"></a>

### WanVideo Uni3C Embeds

工作流标识 `WanVideoUni3C_embeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Uni3C Embeds"]
    A["controlnet · WANVIDEOCONTROLNET<br/>strength · FLOAT<br/>start_percent · FLOAT<br/>end_percent · FLOAT"] -->|必填| N
    B["render_latent · LATENT<br/>render_mask · MASK<br/>offload · BOOLEAN"] -->|可选| N
    N -->|输出| Z["uni3c_embeds · UNI3C_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `controlnet` | `WANVIDEOCONTROLNET` | — |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `render_latent` | `LATENT` | 潜空间样本 |
| 可选 | `render_mask` | `MASK` | 遮罩 |
| 可选 | `offload` | `BOOLEAN` | 布尔值 |
| 输出 1 | `uni3c_embeds` | `UNI3C_EMBEDS` | — |

<a name="node-126"></a>

### WanVideo UniAnimate DWPose Detector

工作流标识 `WanVideoUniAnimateDWPoseDetector`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo UniAnimate DWPose Detector"]
    A["pose_images · IMAGE<br/>score_threshold · FLOAT<br/>stick_width · INT<br/>draw_body · BOOLEAN<br/>另有 7 项"] -->|必填| N
    B["reference_pose_image · IMAGE"] -->|可选| N
    N -->|输出| Z["poses · IMAGE<br/>reference_pose · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pose_images` | `IMAGE` | 图像批次 |
| 必填 | `score_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `stick_width` | `INT` | 1 ～ 100 |
| 必填 | `draw_body` | `BOOLEAN` | 布尔值 |
| 必填 | `body_keypoint_size` | `INT` | 0 ～ 100 |
| 必填 | `draw_feet` | `BOOLEAN` | 布尔值 |
| 必填 | `draw_hands` | `BOOLEAN` | 布尔值 |
| 必填 | `hand_keypoint_size` | `INT` | 0 ～ 100 |
| 必填 | `colorspace` | `COMBO` | 下拉选项 |
| 必填 | `handle_not_detected` | `COMBO` | 下拉选项 |
| 必填 | `draw_head` | `BOOLEAN` | 布尔值 |
| 可选 | `reference_pose_image` | `IMAGE` | 图像批次 |
| 输出 1 | `poses` | `IMAGE` | 图像批次 |
| 输出 2 | `reference_pose` | `IMAGE` | 图像批次 |

<a name="node-127"></a>

### WanVideo UniAnimate Pose Input

工作流标识 `WanVideoUniAnimatePoseInput`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo UniAnimate Pose Input"]
    A["pose_images · IMAGE<br/>strength · FLOAT<br/>start_percent · FLOAT<br/>end_percent · FLOAT"] -->|必填| N
    B["reference_pose_image · IMAGE"] -->|可选| N
    N -->|输出| Z["unianimate_poses · UNIANIMATE_POSE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pose_images` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `reference_pose_image` | `IMAGE` | 图像批次 |
| 输出 1 | `unianimate_poses` | `UNIANIMATE_POSE` | — |

<a name="node-128"></a>

### WanVideo UniLumos Embeds

工作流标识 `WanVideoUniLumosEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo UniLumos Embeds"]
    A["width · INT<br/>height · INT<br/>num_frames · INT"] -->|必填| N
    B["foreground_latents · LATENT<br/>background_latents · LATENT"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 8096 |
| 必填 | `height` | `INT` | 64 ～ 8096 |
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 可选 | `foreground_latents` | `LATENT` | 潜空间样本 |
| 可选 | `background_latents` | `LATENT` | 潜空间样本 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-129"></a>

### WanVideo VACE Encode

工作流标识 `WanVideoVACEEncode`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo VACE Encode"]
    A["vae · WANVAE<br/>width · INT<br/>height · INT<br/>num_frames · INT<br/>另有 3 项"] -->|必填| N
    B["input_frames · IMAGE<br/>ref_images · IMAGE<br/>input_masks · MASK<br/>prev_vace_embeds · WANVIDIMAGE_EMBEDS<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["vace_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `width` | `INT` | 64 ～ 8096 |
| 必填 | `height` | `INT` | 64 ～ 8096 |
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `vace_start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `vace_end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `input_frames` | `IMAGE` | 图像批次 |
| 可选 | `ref_images` | `IMAGE` | 图像批次 |
| 可选 | `input_masks` | `MASK` | 遮罩 |
| 可选 | `prev_vace_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 可选 | `tiled_vae` | `BOOLEAN` | 布尔值 |
| 输出 1 | `vace_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-130"></a>

### WanVideo VACE Module Select

工作流标识 `WanVideoVACEModelSelect`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo VACE Module Select"]
    A["vace_model · COMBO"] -->|必填| N
    N -->|输出| Z["extra_model · VACEPATH"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vace_model` | `COMBO` | 下拉选项 |
| 输出 1 | `extra_model` | `VACEPATH` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)
