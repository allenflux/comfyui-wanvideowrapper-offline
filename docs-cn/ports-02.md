# ComfyUI-WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FantasyTalking Model Loader](#node-11) | `FantasyTalkingModelLoader` | 2 / 0 | `FANTASYTALKINGMODEL` |
| [FantasyTalking Wav2Vec Embeds](#node-12) | `FantasyTalkingWav2VecEmbeds` | 7 / 0 | `FANTASYTALKING_EMBEDS` |
| [HuMo Embeds](#node-13) | `HuMoEmbeds` | 7 / 5 | `WANVIDIMAGE_EMBEDS` |
| [Load Lynx Resampler](#node-14) | `LoadLynxResampler` | 2 / 0 | `LYNXRESAMPLER` |
| [Load NLF Model](#node-15) | `LoadNLFModel` | 1 / 1 | `NLFMODEL` |
| [Load VQVAE](#node-16) | `LoadVQVAE` | 1 / 0 | `VQVAE` |
| [LongCat Avatar Whisper Embeds (v1.5)](#node-17) | `LongCatAvatarWhisperEmbeds` | 8 / 4 | `MULTITALK_EMBEDS` · `AUDIO` · `INT` |
| [Lynx Encode Face IP](#node-18) | `LynxEncodeFaceIP` | 2 / 0 | `LYNXIP` |
| [Lynx InsightFace Crop](#node-19) | `LynxInsightFaceCrop` | 1 / 0 | `IMAGE` |
| [Mocha Embeds](#node-20) | `MochaEmbeds` | 5 / 2 | `WANVIDIMAGE_EMBEDS` |

<a name="node-11"></a>

### FantasyTalking Model Loader

工作流标识 `FantasyTalkingModelLoader`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["FantasyTalking Model Loader"]
    A["model · COMBO<br/>base_precision · COMBO"] -->|必填| N
    N -->|输出| Z["model · FANTASYTALKINGMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `base_precision` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `FANTASYTALKINGMODEL` | — |

<a name="node-12"></a>

### FantasyTalking Wav2Vec Embeds

工作流标识 `FantasyTalkingWav2VecEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["FantasyTalking Wav2Vec Embeds"]
    A["wav2vec_model · WAV2VECMODEL<br/>fantasytalking_model · FANTASYTALKINGMODEL<br/>audio · AUDIO<br/>num_frames · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["fantasytalking_embeds · FANTASYTALKING_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `wav2vec_model` | `WAV2VECMODEL` | — |
| 必填 | `fantasytalking_model` | `FANTASYTALKINGMODEL` | — |
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `num_frames` | `INT` | 1 ～ 1000 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 60.0 |
| 必填 | `audio_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `audio_cfg_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 输出 1 | `fantasytalking_embeds` | `FANTASYTALKING_EMBEDS` | — |

<a name="node-13"></a>

### HuMo Embeds

工作流标识 `HuMoEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["HuMo Embeds"]
    A["num_frames · INT<br/>width · INT<br/>height · INT<br/>audio_scale · FLOAT<br/>另有 3 项"] -->|必填| N
    B["whisper_model · WHISPERMODEL<br/>vae · WANVAE<br/>reference_images · IMAGE<br/>audio · AUDIO<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `num_frames` | `INT` | -1 ～ 10000 |
| 必填 | `width` | `INT` | 64 ～ 4096 |
| 必填 | `height` | `INT` | 64 ～ 4096 |
| 必填 | `audio_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `audio_cfg_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `audio_start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `whisper_model` | `WHISPERMODEL` | — |
| 可选 | `vae` | `WANVAE` | — |
| 可选 | `reference_images` | `IMAGE` | 图像批次 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `tiled_vae` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-14"></a>

### Load Lynx Resampler

工作流标识 `LoadLynxResampler`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["Load Lynx Resampler"]
    A["model_name · COMBO<br/>precision · COMBO"] -->|必填| N
    N -->|输出| Z["resampler · LYNXRESAMPLER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | `fp32` / `bf16` / `fp16` |
| 输出 1 | `resampler` | `LYNXRESAMPLER` | — |

<a name="node-15"></a>

### Load NLF Model

工作流标识 `LoadNLFModel`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["Load NLF Model"]
    A["nlf_model · COMBO"] -->|必填| N
    B["warmup · BOOLEAN"] -->|可选| N
    N -->|输出| Z["nlf_model · NLFMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `nlf_model` | `COMBO` | 下拉选项 |
| 可选 | `warmup` | `BOOLEAN` | 布尔值 |
| 输出 1 | `nlf_model` | `NLFMODEL` | — |

<a name="node-16"></a>

### Load VQVAE

工作流标识 `LoadVQVAE`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["Load VQVAE"]
    A["model_name · COMBO"] -->|必填| N
    N -->|输出| Z["vqvae · VQVAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `vqvae` | `VQVAE` | — |

<a name="node-17"></a>

### LongCat Avatar Whisper Embeds (v1.5)

工作流标识 `LongCatAvatarWhisperEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["LongCat Avatar Whisper Embeds (v1.5)"]
    A["whisper_model · WHISPERMODEL<br/>audio_1 · AUDIO<br/>normalize_loudness · BOOLEAN<br/>num_frames · INT<br/>另有 4 项"] -->|必填| N
    B["audio_2 · AUDIO<br/>audio_3 · AUDIO<br/>audio_4 · AUDIO<br/>ref_target_masks · MASK"] -->|可选| N
    N -->|输出| Z["multitalk_embeds · MULTITALK_EMBEDS<br/>audio · AUDIO<br/>num_frames · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `whisper_model` | `WHISPERMODEL` | — |
| 必填 | `audio_1` | `AUDIO` | 音频 |
| 必填 | `normalize_loudness` | `BOOLEAN` | 布尔值 |
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 60.0 |
| 必填 | `audio_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `audio_cfg_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `multi_audio_type` | `COMBO` | 下拉选项 |
| 可选 | `audio_2` | `AUDIO` | 音频 |
| 可选 | `audio_3` | `AUDIO` | 音频 |
| 可选 | `audio_4` | `AUDIO` | 音频 |
| 可选 | `ref_target_masks` | `MASK` | 遮罩 |
| 输出 1 | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `num_frames` | `INT` | 整数 |

<a name="node-18"></a>

### Lynx Encode Face IP

工作流标识 `LynxEncodeFaceIP`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["Lynx Encode Face IP"]
    A["resampler · LYNXRESAMPLER<br/>ip_image · IMAGE"] -->|必填| N
    N -->|输出| Z["lynx_face_embeds · LYNXIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `resampler` | `LYNXRESAMPLER` | — |
| 必填 | `ip_image` | `IMAGE` | 图像批次 |
| 输出 1 | `lynx_face_embeds` | `LYNXIP` | — |

<a name="node-19"></a>

### Lynx InsightFace Crop

工作流标识 `LynxInsightFaceCrop`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["Lynx InsightFace Crop"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["ip_image · IMAGE<br/>ref_image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `ip_image` | `IMAGE` | 图像批次 |
| 输出 2 | `ref_image` | `IMAGE` | 图像批次 |

<a name="node-20"></a>

### Mocha Embeds

工作流标识 `MochaEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["Mocha Embeds"]
    A["vae · WANVAE<br/>force_offload · BOOLEAN<br/>input_video · IMAGE<br/>mask · MASK<br/>另有 1 项"] -->|必填| N
    B["ref2 · IMAGE<br/>tiled_vae · BOOLEAN"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `input_video` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `ref1` | `IMAGE` | 图像批次 |
| 可选 | `ref2` | `IMAGE` | 图像批次 |
| 可选 | `tiled_vae` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
