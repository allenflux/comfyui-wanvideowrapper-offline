# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [WanVideo MiniMax Remover Embeds](#node-91) | `WanVideoMiniMaxRemoverEmbeds` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Model Loader](#node-92) | `WanVideoModelLoader` | 4 / 10 | `WANVIDEOMODEL` |
| [WanVideo MTV Crafter Motion](#node-93) | `WanVideoAddMTVMotion` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Pass Images From Samples](#node-94) | `WanVideoPassImagesFromSamples` | 1 / 0 | `IMAGE` · `STRING` |
| [WanVideo Phantom Embeds](#node-95) | `WanVideoPhantomEmbeds` | 5 / 4 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Preview Embeds](#node-96) | `WanVideoPreviewEmbeds` | 1 / 0 | `LATENT` · `MASK` |
| [WanVideo RealisDance Latents](#node-97) | `WanVideoRealisDanceLatents` | 3 / 2 | `ADD_COND_LATENTS` |
| [WanVideo ReCamMaster Camera Embed](#node-98) | `WanVideoReCamMasterCameraEmbed` | 2 / 0 | `WANVIDIMAGE_EMBEDS` · `CAMERAPOSES` |
| [WanVideo ReCamMaster Default Camera](#node-99) | `WanVideoReCamMasterDefaultCamera` | 2 / 0 | `CAMERAPOSES` |
| [WanVideo ReCamMaster Generate Orbit Camera](#node-100) | `WanVideoReCamMasterGenerateOrbitCamera` | 2 / 0 | `CAMERAPOSES` |

<a name="node-91"></a>

### WanVideo MiniMax Remover Embeds

Workflow ID `WanVideoMiniMaxRemoverEmbeds` · Menu `WanVideoWrapper`

![WanVideo MiniMax Remover Embeds · wiring diagram](../docs-cn/art/node-091.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 8096 |
| Required | `height` | `INT` | 64 to 8096 |
| Required | `num_frames` | `INT` | 1 to 10000 |
| Required | `latents` | `LATENT` | Latent samples |
| Required | `mask_latents` | `LATENT` | Latent samples |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-92"></a>

### WanVideo Model Loader

Workflow ID `WanVideoModelLoader` · Menu `WanVideoWrapper`

![WanVideo Model Loader · wiring diagram](../docs-cn/art/node-092.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `base_precision` | `COMBO` | Dropdown |
| Required | `quantization` | `COMBO` | Dropdown |
| Required | `load_device` | `COMBO` | Dropdown |
| Optional | `attention_mode` | `COMBO` | Dropdown |
| Optional | `compile_args` | `WANCOMPILEARGS` | — |
| Optional | `block_swap_args` | `BLOCKSWAPARGS` | — |
| Optional | `lora` | `WANVIDLORA` | — |
| Optional | `vram_management_args` | `VRAM_MANAGEMENTARGS` | — |
| Optional | `extra_model` | `VACEPATH` | — |
| Optional | `fantasytalking_model` | `FANTASYTALKINGMODEL` | — |
| Optional | `multitalk_model` | `MULTITALKMODEL` | — |
| Optional | `fantasyportrait_model` | `FANTASYPORTRAITMODEL` | — |
| Optional | `rms_norm_function` | `COMBO` | Dropdown |
| Output 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-93"></a>

### WanVideo MTV Crafter Motion

Workflow ID `WanVideoAddMTVMotion` · Menu `WanVideoWrapper`

![WanVideo MTV Crafter Motion · wiring diagram](../docs-cn/art/node-093.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `mtv_crafter_motion` | `MTVCRAFTERMOTION` | — |
| Required | `strength` | `FLOAT` | 0.0 to 100.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-94"></a>

### WanVideo Pass Images From Samples

Workflow ID `WanVideoPassImagesFromSamples` · Menu `WanVideoWrapper`

![WanVideo Pass Images From Samples · wiring diagram](../docs-cn/art/node-094.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `output_path` | `STRING` | Text |

<a name="node-95"></a>

### WanVideo Phantom Embeds

Workflow ID `WanVideoPhantomEmbeds` · Menu `WanVideoWrapper`

![WanVideo Phantom Embeds · wiring diagram](../docs-cn/art/node-095.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `num_frames` | `INT` | 1 to 10000 |
| Required | `phantom_latent_1` | `LATENT` | Latent samples |
| Required | `phantom_cfg_scale` | `FLOAT` | 0.0 to 10.0 |
| Required | `phantom_start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `phantom_end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `phantom_latent_2` | `LATENT` | Latent samples |
| Optional | `phantom_latent_3` | `LATENT` | Latent samples |
| Optional | `phantom_latent_4` | `LATENT` | Latent samples |
| Optional | `vace_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-96"></a>

### WanVideo Preview Embeds

Workflow ID `WanVideoPreviewEmbeds` · Menu `WanVideoWrapper`

![WanVideo Preview Embeds · wiring diagram](../docs-cn/art/node-096.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Output 1 | `image_embeds` | `LATENT` | Latent samples |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-97"></a>

### WanVideo RealisDance Latents

Workflow ID `WanVideoRealisDanceLatents` · Menu `WanVideoWrapper`

![WanVideo RealisDance Latents · wiring diagram](../docs-cn/art/node-097.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ref_latent` | `LATENT` | Latent samples |
| Required | `pose_cond_start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `pose_cond_end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `smpl_latent` | `LATENT` | Latent samples |
| Optional | `hamer_latent` | `LATENT` | Latent samples |
| Output 1 | `add_cond_latents` | `ADD_COND_LATENTS` | — |

<a name="node-98"></a>

### WanVideo ReCamMaster Camera Embed

Workflow ID `WanVideoReCamMasterCameraEmbed` · Menu `WanVideoWrapper`

![WanVideo ReCamMaster Camera Embed · wiring diagram](../docs-cn/art/node-098.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `camera_poses` | `CAMERAPOSES` | — |
| Required | `latents` | `LATENT` | Latent samples |
| Output 1 | `camera_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Output 2 | `camera_poses` | `CAMERAPOSES` | — |

<a name="node-99"></a>

### WanVideo ReCamMaster Default Camera

Workflow ID `WanVideoReCamMasterDefaultCamera` · Menu `WanVideoWrapper`

![WanVideo ReCamMaster Default Camera · wiring diagram](../docs-cn/art/node-099.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `camera_type` | `COMBO` | Dropdown |
| Required | `latents` | `LATENT` | Latent samples |
| Output 1 | `camera_poses` | `CAMERAPOSES` | — |

<a name="node-100"></a>

### WanVideo ReCamMaster Generate Orbit Camera

Workflow ID `WanVideoReCamMasterGenerateOrbitCamera` · Menu `WanVideoWrapper`

![WanVideo ReCamMaster Generate Orbit Camera · wiring diagram](../docs-cn/art/node-100.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `num_frames` | `INT` | 1 to 1000 |
| Required | `degrees` | `INT` | -180 to 180 |
| Output 1 | `camera_poses` | `CAMERAPOSES` | — |

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)
