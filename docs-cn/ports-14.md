# ComfyUI-WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo VACE Start To End Frame](#node-131) | `WanVideoVACEStartToEndFrame` | 2 / 6 | `IMAGE` · `MASK` |
| [WanVideo VAE Loader](#node-132) | `WanVideoVAELoader` | 1 / 4 | `WANVAE` |
| [WanVideo VRAM Management](#node-133) | `WanVideoVRAMManagement` | 1 / 0 | `VRAM_MANAGEMENTARGS` |
| [WanVideoLongCatAvatarExtendEmbeds](#node-134) | `WanVideoLongCatAvatarExtendEmbeds` | 8 / 4 | `WANVIDIMAGE_EMBEDS` · `LATENT` |
| [WanVideoSampler v2 Extra Args](#node-135) | `WanVideoSamplerExtraArgs` | 0 / 12 | `WANVIDSAMPLEREXTRAARGS` |
| [Wav2vec2 Model Loader](#node-136) | `Wav2VecModelLoader` | 3 / 0 | `WAV2VECMODEL` |
| [Whisper Model Loader](#node-137) | `WhisperModelLoader` | 3 / 0 | `WHISPERMODEL` |
| [Ovi MMAudio VAE Loader](#node-138) | `OviMMAudioVAELoader` | 3 / 0 | `MMAUDIOVAE` |
| [WanVideo Add MMAudio To Latents](#node-139) | `WanVideoAddOviAudioToLatents` | 2 / 0 | `LATENT` |
| [WanVideo Decode Ovi Audio](#node-140) | `WanVideoDecodeOviAudio` | 2 / 0 | `AUDIO` |

<a name="node-131"></a>

### WanVideo VACE Start To End Frame

工作流标识 `WanVideoVACEStartToEndFrame`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo VACE Start To End Frame"]
    A["num_frames · INT<br/>empty_frame_level · FLOAT"] -->|必填| N
    B["start_image · IMAGE<br/>end_image · IMAGE<br/>control_images · IMAGE<br/>inpaint_mask · MASK<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>masks · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 必填 | `empty_frame_level` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `start_image` | `IMAGE` | 图像批次 |
| 可选 | `end_image` | `IMAGE` | 图像批次 |
| 可选 | `control_images` | `IMAGE` | 图像批次 |
| 可选 | `inpaint_mask` | `MASK` | 遮罩 |
| 可选 | `start_index` | `INT` | 0 ～ 10000 |
| 可选 | `end_index` | `INT` | -10000 ～ 10000 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `masks` | `MASK` | 遮罩 |

<a name="node-132"></a>

### WanVideo VAE Loader

工作流标识 `WanVideoVAELoader`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo VAE Loader"]
    A["model_name · COMBO"] -->|必填| N
    B["precision · COMBO<br/>compile_args · WANCOMPILEARGS<br/>use_cpu_cache · BOOLEAN<br/>verbose · BOOLEAN"] -->|可选| N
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
| 可选 | `compile_args` | `WANCOMPILEARGS` | — |
| 可选 | `use_cpu_cache` | `BOOLEAN` | 布尔值 |
| 可选 | `verbose` | `BOOLEAN` | 布尔值 |
| 输出 1 | `vae` | `WANVAE` | — |

<a name="node-133"></a>

### WanVideo VRAM Management

工作流标识 `WanVideoVRAMManagement`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo VRAM Management"]
    A["offload_percent · FLOAT"] -->|必填| N
    N -->|输出| Z["vram_management_args · VRAM_MANAGEMENTARGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `offload_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `vram_management_args` | `VRAM_MANAGEMENTARGS` | — |

<a name="node-134"></a>

### WanVideoLongCatAvatarExtendEmbeds

工作流标识 `WanVideoLongCatAvatarExtendEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideoLongCatAvatarExtendEmbeds"]
    A["prev_latents · LATENT<br/>audio_embeds · MULTITALK_EMBEDS<br/>num_frames · INT<br/>overlap · INT<br/>另有 4 项"] -->|必填| N
    B["ref_latent · LATENT<br/>samples · LATENT<br/>prev_images · IMAGE<br/>vae · WANVAE"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS<br/>samples_slice · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prev_latents` | `LATENT` | 潜空间样本 |
| 必填 | `audio_embeds` | `MULTITALK_EMBEDS` | — |
| 必填 | `num_frames` | `INT` | 1 ～ 256 |
| 必填 | `overlap` | `INT` | 0 ～ 16 |
| 必填 | `frames_processed` | `INT` | 0 ～ 10000 |
| 必填 | `if_not_enough_audio` | `COMBO` | 下拉选项 |
| 必填 | `ref_frame_index` | `INT` | 0 ～ 1000 |
| 必填 | `ref_mask_frame_range` | `INT` | 0 ～ 20 |
| 可选 | `ref_latent` | `LATENT` | 潜空间样本 |
| 可选 | `samples` | `LATENT` | 潜空间样本 |
| 可选 | `prev_images` | `IMAGE` | 图像批次 |
| 可选 | `vae` | `WANVAE` | — |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 2 | `samples_slice` | `LATENT` | 潜空间样本 |

<a name="node-135"></a>

### WanVideoSampler v2 Extra Args

工作流标识 `WanVideoSamplerExtraArgs`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideoSampler v2 Extra Args"]
    B["riflex_freq_index · INT<br/>feta_args · FETAARGS<br/>context_options · WANVIDCONTEXT<br/>cache_args · CACHEARGS<br/>另有 8 项"] -->|可选| N
    N -->|输出| Z["extra_args · WANVIDSAMPLEREXTRAARGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `riflex_freq_index` | `INT` | 0 ～ 1000 |
| 可选 | `feta_args` | `FETAARGS` | — |
| 可选 | `context_options` | `WANVIDCONTEXT` | — |
| 可选 | `cache_args` | `CACHEARGS` | — |
| 可选 | `slg_args` | `SLGARGS` | — |
| 可选 | `rope_function` | `COMBO` | 下拉选项 |
| 可选 | `loop_args` | `LOOPARGS` | — |
| 可选 | `experimental_args` | `EXPERIMENTALARGS` | — |
| 可选 | `unianimate_poses` | `UNIANIMATE_POSE` | — |
| 可选 | `fantasytalking_embeds` | `FANTASYTALKING_EMBEDS` | — |
| 可选 | `uni3c_embeds` | `UNI3C_EMBEDS` | — |
| 可选 | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |
| 输出 1 | `extra_args` | `WANVIDSAMPLEREXTRAARGS` | — |

<a name="node-136"></a>

### Wav2vec2 Model Loader

工作流标识 `Wav2VecModelLoader`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["Wav2vec2 Model Loader"]
    A["model · COMBO<br/>base_precision · COMBO<br/>load_device · COMBO"] -->|必填| N
    N -->|输出| Z["wav2vec_model · WAV2VECMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `base_precision` | `COMBO` | 下拉选项 |
| 必填 | `load_device` | `COMBO` | 下拉选项 |
| 输出 1 | `wav2vec_model` | `WAV2VECMODEL` | — |

<a name="node-137"></a>

### Whisper Model Loader

工作流标识 `WhisperModelLoader`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["Whisper Model Loader"]
    A["model · COMBO<br/>base_precision · COMBO<br/>load_device · COMBO"] -->|必填| N
    N -->|输出| Z["whisper_model · WHISPERMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `base_precision` | `COMBO` | 下拉选项 |
| 必填 | `load_device` | `COMBO` | 下拉选项 |
| 输出 1 | `whisper_model` | `WHISPERMODEL` | — |

<a name="node-138"></a>

### Ovi MMAudio VAE Loader

工作流标识 `OviMMAudioVAELoader`　·　菜单 `WanVideoWrapper/Ovi`

```mermaid
flowchart LR
    N["Ovi MMAudio VAE Loader"]
    A["vae · COMBO<br/>vocoder · COMBO<br/>precision · COMBO"] -->|必填| N
    N -->|输出| Z["mmaudio_vae · MMAUDIOVAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `COMBO` | 下拉选项 |
| 必填 | `vocoder` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | `bf16` / `fp16` / `fp32` |
| 输出 1 | `mmaudio_vae` | `MMAUDIOVAE` | — |

<a name="node-139"></a>

### WanVideo Add MMAudio To Latents

工作流标识 `WanVideoAddOviAudioToLatents`　·　菜单 `WanVideoWrapper/Ovi`

```mermaid
flowchart LR
    N["WanVideo Add MMAudio To Latents"]
    A["original_samples · LATENT<br/>audio_samples · LATENT"] -->|必填| N
    N -->|输出| Z["samples · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_samples` | `LATENT` | 潜空间样本 |
| 必填 | `audio_samples` | `LATENT` | 潜空间样本 |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |

<a name="node-140"></a>

### WanVideo Decode Ovi Audio

工作流标识 `WanVideoDecodeOviAudio`　·　菜单 `WanVideoWrapper/Ovi`

```mermaid
flowchart LR
    N["WanVideo Decode Ovi Audio"]
    A["mmaudio_vae · MMAUDIOVAE<br/>samples · LATENT"] -->|必填| N
    N -->|输出| Z["audio · AUDIO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mmaudio_vae` | `MMAUDIOVAE` | — |
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 输出 1 | `audio` | `AUDIO` | 音频 |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
