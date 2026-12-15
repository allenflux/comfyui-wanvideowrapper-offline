# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `WanVideoEncode` · Menu `WanVideoWrapper`

![WanVideo Encode · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `WANVAE` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `enable_vae_tiling` | `BOOLEAN` | Boolean |
| Required | `tile_x` | `INT` | 64 to 2048 |
| Required | `tile_y` | `INT` | 64 to 2048 |
| Required | `tile_stride_x` | `INT` | 32 to 2048 |
| Required | `tile_stride_y` | `INT` | 32 to 2048 |
| Optional | `noise_aug_strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `latent_strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `samples` | `LATENT` | Latent samples |

<a name="node-72"></a>

### WanVideo Encode Latent Batch

Workflow ID `WanVideoEncodeLatentBatch` · Menu `WanVideoWrapper`

![WanVideo Encode Latent Batch · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `WANVAE` | — |
| Required | `images` | `IMAGE` | Image batch |
| Required | `enable_vae_tiling` | `BOOLEAN` | Boolean |
| Required | `tile_x` | `INT` | 64 to 2048 |
| Required | `tile_y` | `INT` | 64 to 2048 |
| Required | `tile_stride_x` | `INT` | 32 to 2048 |
| Required | `tile_stride_y` | `INT` | 32 to 2048 |
| Output 1 | `samples` | `LATENT` | Latent samples |

<a name="node-73"></a>

### WanVideo Enhance-A-Video

Workflow ID `WanVideoEnhanceAVideo` · Menu `WanVideoWrapper`

![WanVideo Enhance-A-Video · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight` | `FLOAT` | 0 to 100 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `feta_args` | `FETAARGS` | — |

<a name="node-74"></a>

### WanVideo Experimental Args

Workflow ID `WanVideoExperimentalArgs` · Menu `WanVideoWrapper`

![WanVideo Experimental Args · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video_attention_split_steps` | `STRING` | Text |
| Required | `cfg_zero_star` | `BOOLEAN` | Boolean |
| Required | `use_zero_init` | `BOOLEAN` | Boolean |
| Required | `zero_star_steps` | `INT` | Integer |
| Required | `use_fresca` | `BOOLEAN` | Boolean |
| Required | `fresca_scale_low` | `FLOAT` | 0.0 to 10.0 |
| Required | `fresca_scale_high` | `FLOAT` | 0.0 to 10.0 |
| Required | `fresca_freq_cutoff` | `INT` | 0 to 10000 |
| Required | `use_tcfg` | `BOOLEAN` | Boolean |
| Required | `raag_alpha` | `FLOAT` | 0.0 to 10.0 |
| Required | `bidirectional_sampling` | `BOOLEAN` | Boolean |
| Required | `temporal_score_rescaling` | `BOOLEAN` | Boolean |
| Required | `tsr_k` | `FLOAT` | 0.0 to 100.0 |
| Required | `tsr_sigma` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `exp_args` | `EXPERIMENTALARGS` | — |

<a name="node-75"></a>

### WanVideo Extra Model Select

Workflow ID `WanVideoExtraModelSelect` · Menu `WanVideoWrapper`

![WanVideo Extra Model Select · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `extra_model` | `COMBO` | Dropdown |
| Optional | `prev_model` | `VACEPATH` | — |
| Output 1 | `extra_model` | `VACEPATH` | — |

<a name="node-76"></a>

### WanVideo FlashVSR Decoder Loader

Workflow ID `WanVideoFlashVSRDecoderLoader` · Menu `WanVideoWrapper`

![WanVideo FlashVSR Decoder Loader · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Optional | `precision` | `COMBO` | `fp16` / `fp32` / `bf16` |
| Output 1 | `vae` | `WANVAE` | — |

<a name="node-77"></a>

### WanVideo Free Init Args

Workflow ID `WanVideoFreeInitArgs` · Menu `WanVideoWrapper`

![WanVideo Free Init Args · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `freeinit_num_iters` | `INT` | 1 to 10 |
| Required | `freeinit_method` | `COMBO` | Dropdown |
| Required | `freeinit_n` | `INT` | 1 to 10 |
| Required | `freeinit_d_s` | `FLOAT` | 0.0 to 10.0 |
| Required | `freeinit_d_t` | `FLOAT` | 0.0 to 10.0 |
| Output 1 | `freeinit_args` | `FREEINITARGS` | — |

<a name="node-78"></a>

### WanVideo FunCamera Embeds

Workflow ID `WanVideoFunCameraEmbeds` · Menu `WanVideoWrapper`

![WanVideo FunCamera Embeds · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `poses` | `CAMERACTRL_POSES` | — |
| Required | `width` | `INT` | 64 to 2048 |
| Required | `height` | `INT` | 64 to 29048 |
| Required | `strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-79"></a>

### WanVideo Image Resize To Closest

Workflow ID `WanVideoImageResizeToClosest` · Menu `WanVideoWrapper`

![WanVideo Image Resize To Closest · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `generation_width` | `INT` | 64 to 8096 |
| Required | `generation_height` | `INT` | 64 to 8096 |
| Required | `aspect_ratio_preservation` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |

<a name="node-80"></a>

### WanVideo ImageClip Encode (Deprecated)

Workflow ID `WanVideoImageClipEncode` · Menu `WanVideoWrapper`

![WanVideo ImageClip Encode (Deprecated) · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_vision` | `CLIP_VISION` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `vae` | `WANVAE` | — |
| Required | `generation_width` | `INT` | 64 to 8096 |
| Required | `generation_height` | `INT` | 64 to 8096 |
| Required | `num_frames` | `INT` | 1 to 10000 |
| Optional | `force_offload` | `BOOLEAN` | Boolean |
| Optional | `noise_aug_strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `latent_strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `clip_embed_strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `adjust_resolution` | `BOOLEAN` | Boolean |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
