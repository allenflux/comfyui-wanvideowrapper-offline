# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `WanVideoPromptExtenderSelect` · Menu `WanVideoWrapper`

![Wan Video Prompt Extender Select · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `max_new_tokens` | `INT` | 1 to 2048 |
| Required | `system_prompt` | `COMBO` | Dropdown |
| Optional | `custom_system_prompt` | `STRING` | Connected input |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `extender_args` | `WANVIDEOPROMPTEXTENDER_ARGS` | — |

<a name="node-32"></a>

### WanMove Native

Workflow ID `WanMove_native` · Menu `WanVideoWrapper`

![WanMove Native · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `track_coords` | `STRING` | Connected input |
| Optional | `track_mask` | `MASK` | Mask |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `tracks` | `TRACKS` | — |

<a name="node-33"></a>

### WanVideo Add Bindweave Embeds

Workflow ID `WanVideoAddBindweaveEmbeds` · Menu `WanVideoWrapper`

![WanVideo Add Bindweave Embeds · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `reference_latents` | `LATENT` | Latent samples |
| Optional | `ref_masks` | `MASK` | Mask |
| Optional | `qwenvl_embeds_pos` | `QWENVL_EMBEDS` | — |
| Optional | `qwenvl_embeds_neg` | `QWENVL_EMBEDS` | — |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Output 2 | `image_embed_preview` | `LATENT` | Latent samples |
| Output 3 | `mask_preview` | `MASK` | Mask |

<a name="node-34"></a>

### WanVideo Add Control Embeds

Workflow ID `WanVideoAddControlEmbeds` · Menu `WanVideoWrapper`

![WanVideo Add Control Embeds · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `latents` | `LATENT` | Latent samples |
| Optional | `fun_ref_image` | `LATENT` | Latent samples |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-35"></a>

### WanVideo Add Dual Control Embeds

Workflow ID `WanVideoAddDualControlEmbeds` · Menu `WanVideoWrapper`

![WanVideo Add Dual Control Embeds · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `vae` | `WANVAE` | — |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `first_frame_noise_level` | `FLOAT` | 0.0 to 1.0 |
| Optional | `dense` | `IMAGE` | Image batch |
| Optional | `sparse` | `IMAGE` | Image batch |
| Optional | `prev_images` | `IMAGE` | Image batch |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-36"></a>

### WanVideo Add Extra Latent

Workflow ID `WanVideoAddExtraLatent` · Menu `WanVideoWrapper`

![WanVideo Add Extra Latent · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `extra_latents` | `LATENT` | Latent samples |
| Required | `latent_index` | `INT` | -1000 to 1000 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-37"></a>

### WanVideo Add FlashVSR Input

Workflow ID `WanVideoAddFlashVSRInput` · Menu `WanVideoWrapper`

![WanVideo Add FlashVSR Input · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `images` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 2.0 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-38"></a>

### WanVideo Add LucyEdit Latents

Workflow ID `WanVideoAddLucyEditLatents` · Menu `WanVideoWrapper`

![WanVideo Add LucyEdit Latents · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `extra_latents` | `LATENT` | Latent samples |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-39"></a>

### WanVideo Add Lynx Embeds

Workflow ID `WanVideoAddLynxEmbeds` · Menu `WanVideoWrapper`

![WanVideo Add Lynx Embeds · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `ip_scale` | `FLOAT` | 0.0 to 100.0 |
| Required | `ref_scale` | `FLOAT` | 0.0 to 100.0 |
| Required | `lynx_cfg_scale` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `vae` | `WANVAE` | — |
| Optional | `lynx_ip_embeds` | `LYNXIP` | — |
| Optional | `ref_image` | `IMAGE` | Image batch |
| Optional | `ref_text_embed` | `WANVIDEOTEXTEMBEDS` | — |
| Optional | `ref_blocks_to_use` | `STRING` | Connected input |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-40"></a>

### WanVideo Add OneToAll Extend Embeds

Workflow ID `WanVideoAddOneToAllExtendEmbeds` · Menu `WanVideoWrapper`

![WanVideo Add OneToAll Extend Embeds · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `prev_latents` | `LATENT` | Latent samples |
| Required | `window_size` | `INT` | 1 to 256 |
| Required | `overlap` | `INT` | 0 to 64 |
| Required | `frames_processed` | `INT` | 0 to 10000 |
| Required | `if_not_enough_frames` | `COMBO` | Dropdown |
| Optional | `pose_images` | `IMAGE` | Image batch |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Output 2 | `pose_slice` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
