# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `WanVideoVACEStartToEndFrame` · Menu `WanVideoWrapper`

![WanVideo VACE Start To End Frame · wiring diagram](../docs-cn/art/node-131.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `num_frames` | `INT` | 1 to 10000 |
| Required | `empty_frame_level` | `FLOAT` | 0.0 to 1.0 |
| Optional | `start_image` | `IMAGE` | Image batch |
| Optional | `end_image` | `IMAGE` | Image batch |
| Optional | `control_images` | `IMAGE` | Image batch |
| Optional | `inpaint_mask` | `MASK` | Mask |
| Optional | `start_index` | `INT` | 0 to 10000 |
| Optional | `end_index` | `INT` | -10000 to 10000 |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `masks` | `MASK` | Mask |

<a name="node-132"></a>

### WanVideo VAE Loader

Workflow ID `WanVideoVAELoader` · Menu `WanVideoWrapper`

![WanVideo VAE Loader · wiring diagram](../docs-cn/art/node-132.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Optional | `precision` | `COMBO` | `fp16` / `fp32` / `bf16` |
| Optional | `compile_args` | `WANCOMPILEARGS` | — |
| Optional | `use_cpu_cache` | `BOOLEAN` | Boolean |
| Optional | `verbose` | `BOOLEAN` | Boolean |
| Output 1 | `vae` | `WANVAE` | — |

<a name="node-133"></a>

### WanVideo VRAM Management

Workflow ID `WanVideoVRAMManagement` · Menu `WanVideoWrapper`

![WanVideo VRAM Management · wiring diagram](../docs-cn/art/node-133.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `offload_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `vram_management_args` | `VRAM_MANAGEMENTARGS` | — |

<a name="node-134"></a>

### WanVideoLongCatAvatarExtendEmbeds

Workflow ID `WanVideoLongCatAvatarExtendEmbeds` · Menu `WanVideoWrapper`

![WanVideoLongCatAvatarExtendEmbeds · wiring diagram](../docs-cn/art/node-134.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prev_latents` | `LATENT` | Latent samples |
| Required | `audio_embeds` | `MULTITALK_EMBEDS` | — |
| Required | `num_frames` | `INT` | 1 to 256 |
| Required | `overlap` | `INT` | 0 to 16 |
| Required | `frames_processed` | `INT` | 0 to 10000 |
| Required | `if_not_enough_audio` | `COMBO` | Dropdown |
| Required | `ref_frame_index` | `INT` | 0 to 1000 |
| Required | `ref_mask_frame_range` | `INT` | 0 to 20 |
| Optional | `ref_latent` | `LATENT` | Latent samples |
| Optional | `samples` | `LATENT` | Latent samples |
| Optional | `prev_images` | `IMAGE` | Image batch |
| Optional | `vae` | `WANVAE` | — |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Output 2 | `samples_slice` | `LATENT` | Latent samples |

<a name="node-135"></a>

### WanVideoSampler v2 Extra Args

Workflow ID `WanVideoSamplerExtraArgs` · Menu `WanVideoWrapper`

![WanVideoSampler v2 Extra Args · wiring diagram](../docs-cn/art/node-135.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `riflex_freq_index` | `INT` | 0 to 1000 |
| Optional | `feta_args` | `FETAARGS` | — |
| Optional | `context_options` | `WANVIDCONTEXT` | — |
| Optional | `cache_args` | `CACHEARGS` | — |
| Optional | `slg_args` | `SLGARGS` | — |
| Optional | `rope_function` | `COMBO` | Dropdown |
| Optional | `loop_args` | `LOOPARGS` | — |
| Optional | `experimental_args` | `EXPERIMENTALARGS` | — |
| Optional | `unianimate_poses` | `UNIANIMATE_POSE` | — |
| Optional | `fantasytalking_embeds` | `FANTASYTALKING_EMBEDS` | — |
| Optional | `uni3c_embeds` | `UNI3C_EMBEDS` | — |
| Optional | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |
| Output 1 | `extra_args` | `WANVIDSAMPLEREXTRAARGS` | — |

<a name="node-136"></a>

### Wav2vec2 Model Loader

Workflow ID `Wav2VecModelLoader` · Menu `WanVideoWrapper`

![Wav2vec2 Model Loader · wiring diagram](../docs-cn/art/node-136.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `base_precision` | `COMBO` | Dropdown |
| Required | `load_device` | `COMBO` | Dropdown |
| Output 1 | `wav2vec_model` | `WAV2VECMODEL` | — |

<a name="node-137"></a>

### Whisper Model Loader

Workflow ID `WhisperModelLoader` · Menu `WanVideoWrapper`

![Whisper Model Loader · wiring diagram](../docs-cn/art/node-137.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `base_precision` | `COMBO` | Dropdown |
| Required | `load_device` | `COMBO` | Dropdown |
| Output 1 | `whisper_model` | `WHISPERMODEL` | — |

<a name="node-138"></a>

### Ovi MMAudio VAE Loader

Workflow ID `OviMMAudioVAELoader` · Menu `WanVideoWrapper/Ovi`

![Ovi MMAudio VAE Loader · wiring diagram](../docs-cn/art/node-138.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `COMBO` | Dropdown |
| Required | `vocoder` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | `bf16` / `fp16` / `fp32` |
| Output 1 | `mmaudio_vae` | `MMAUDIOVAE` | — |

<a name="node-139"></a>

### WanVideo Add MMAudio To Latents

Workflow ID `WanVideoAddOviAudioToLatents` · Menu `WanVideoWrapper/Ovi`

![WanVideo Add MMAudio To Latents · wiring diagram](../docs-cn/art/node-139.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_samples` | `LATENT` | Latent samples |
| Required | `audio_samples` | `LATENT` | Latent samples |
| Output 1 | `samples` | `LATENT` | Latent samples |

<a name="node-140"></a>

### WanVideo Decode Ovi Audio

Workflow ID `WanVideoDecodeOviAudio` · Menu `WanVideoWrapper/Ovi`

![WanVideo Decode Ovi Audio · wiring diagram](../docs-cn/art/node-140.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mmaudio_vae` | `MMAUDIOVAE` | — |
| Required | `samples` | `LATENT` | Latent samples |
| Output 1 | `audio` | `AUDIO` | Audio |

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)
