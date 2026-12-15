# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [WanVideo Add OneToAll Pose Embeds](#node-41) | `WanVideoAddOneToAllPoseEmbeds` | 5 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add OneToAll Reference Embeds](#node-42) | `WanVideoAddOneToAllReferenceEmbeds` | 6 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Pusa Noise](#node-43) | `WanVideoAddPusaNoise` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add S2V Embeds](#node-44) | `WanVideoAddS2VEmbeds` | 5 / 5 | `WANVIDIMAGE_EMBEDS` · `INT` |
| [WanVideo Add SCAIL Pose Embeds](#node-45) | `WanVideoAddSCAILPoseEmbeds` | 6 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add SCAIL Reference Embeds](#node-46) | `WanVideoAddSCAILReferenceEmbeds` | 6 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add StandIn Latent](#node-47) | `WanVideoAddStandInLatent` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add SteadyDancer Embeds](#node-48) | `WanVideoAddSteadyDancerEmbeds` | 6 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add StoryMem Latents](#node-49) | `WanVideoAddStoryMemLatents` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add TTMLatents](#node-50) | `WanVideoAddTTMLatents` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |

<a name="node-41"></a>

### WanVideo Add OneToAll Pose Embeds

Workflow ID `WanVideoAddOneToAllPoseEmbeds` · Menu `WanVideoWrapper`

![WanVideo Add OneToAll Pose Embeds · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `pose_images` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `pose_prefix_image` | `IMAGE` | Image batch |
| Optional | `pose_cfg_scale` | `FLOAT` | 0.0 to 10.0 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-42"></a>

### WanVideo Add OneToAll Reference Embeds

Workflow ID `WanVideoAddOneToAllReferenceEmbeds` · Menu `WanVideoWrapper`

![WanVideo Add OneToAll Reference Embeds · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `vae` | `WANVAE` | — |
| Required | `ref_image` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `ref_mask` | `MASK` | Mask |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-43"></a>

### WanVideo Add Pusa Noise

Workflow ID `WanVideoAddPusaNoise` · Menu `WanVideoWrapper`

![WanVideo Add Pusa Noise · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `noise_multipliers` | `FLOAT` | 0.0 to 100.0 |
| Required | `noisy_steps` | `INT` | -1 to 1000 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-44"></a>

### WanVideo Add S2V Embeds

Workflow ID `WanVideoAddS2VEmbeds` · Menu `WanVideoWrapper`

![WanVideo Add S2V Embeds · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `frame_window_size` | `INT` | 1 to 100000 |
| Required | `audio_scale` | `FLOAT` | 0.0 to 10.0 |
| Required | `pose_start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `pose_end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `audio_encoder_output` | `AUDIO_ENCODER_OUTPUT` | — |
| Optional | `ref_latent` | `LATENT` | Latent samples |
| Optional | `pose_latent` | `LATENT` | Latent samples |
| Optional | `vae` | `WANVAE` | — |
| Optional | `enable_framepack` | `BOOLEAN` | Boolean |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Output 2 | `audio_frame_count` | `INT` | Integer |

<a name="node-45"></a>

### WanVideo Add SCAIL Pose Embeds

Workflow ID `WanVideoAddSCAILPoseEmbeds` · Menu `WanVideoWrapper`

![WanVideo Add SCAIL Pose Embeds · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `vae` | `WANVAE` | — |
| Required | `pose_images` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-46"></a>

### WanVideo Add SCAIL Reference Embeds

Workflow ID `WanVideoAddSCAILReferenceEmbeds` · Menu `WanVideoWrapper`

![WanVideo Add SCAIL Reference Embeds · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `vae` | `WANVAE` | — |
| Required | `ref_image` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `clip_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-47"></a>

### WanVideo Add StandIn Latent

Workflow ID `WanVideoAddStandInLatent` · Menu `WanVideoWrapper`

![WanVideo Add StandIn Latent · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `ip_image_latent` | `LATENT` | Latent samples |
| Required | `freq_offset` | `INT` | 0 to 100 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-48"></a>

### WanVideo Add SteadyDancer Embeds

Workflow ID `WanVideoAddSteadyDancerEmbeds` · Menu `WanVideoWrapper`

![WanVideo Add SteadyDancer Embeds · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `pose_latents_positive` | `LATENT` | Latent samples |
| Required | `pose_strength_spatial` | `FLOAT` | 0.0 to 100.0 |
| Required | `pose_strength_temporal` | `FLOAT` | 0.0 to 100.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `pose_latents_negative` | `LATENT` | Latent samples |
| Optional | `clip_vision_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-49"></a>

### WanVideo Add StoryMem Latents

Workflow ID `WanVideoAddStoryMemLatents` · Menu `WanVideoWrapper`

![WanVideo Add StoryMem Latents · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `WANVAE` | — |
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `memory_images` | `IMAGE` | Image batch |
| Required | `rope_negative_offset` | `BOOLEAN` | Boolean |
| Required | `rope_negative_offset_frames` | `INT` | 0 to 100 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-50"></a>

### WanVideo Add TTMLatents

Workflow ID `WanVideoAddTTMLatents` · Menu `WanVideoWrapper`

![WanVideo Add TTMLatents · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `reference_latents` | `LATENT` | Latent samples |
| Required | `mask` | `MASK` | Mask |
| Required | `start_step` | `INT` | -1 to 1000 |
| Required | `end_step` | `INT` | 1 to 1000 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
