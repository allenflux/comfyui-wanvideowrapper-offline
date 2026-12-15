# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [WanVideo Combine Embeds](#node-61) | `WanVideoCombineEmbeds` | 2 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Context Options](#node-62) | `WanVideoContextOptions` | 6 / 2 | `WANVIDCONTEXT` |
| [WanVideo Control Embeds](#node-63) | `WanVideoControlEmbeds` | 3 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Controlnet Apply](#node-64) | `WanVideoControlnet` | 7 / 0 | `WANVIDEOMODEL` |
| [WanVideo Controlnet Loader](#node-65) | `WanVideoControlnetLoader` | 4 / 0 | `WANVIDEOCONTROLNET` |
| [WanVideo Decode](#node-66) | `WanVideoDecode` | 7 / 1 | `IMAGE` |
| [WanVideo Diffusion Forcing Sampler](#node-67) | `WanVideoDiffusionForcingSampler` | 11 / 8 | `LATENT` |
| [WanVideo Draw WanMove Tracks](#node-68) | `WanVideoWanDrawWanMoveTracks` | 2 / 4 | `IMAGE` |
| [WanVideo EasyCache](#node-69) | `WanVideoEasyCache` | 4 / 0 | `CACHEARGS` |
| [WanVideo Empty Embeds](#node-70) | `WanVideoEmptyEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |

<a name="node-61"></a>

### WanVideo Combine Embeds

Workflow ID `WanVideoCombineEmbeds` · Menu `WanVideoWrapper`

![WanVideo Combine Embeds · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `embeds_1` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `embeds_2` | `WANVIDIMAGE_EMBEDS` | — |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-62"></a>

### WanVideo Context Options

Workflow ID `WanVideoContextOptions` · Menu `WanVideoWrapper`

![WanVideo Context Options · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `context_schedule` | `COMBO` | Dropdown |
| Required | `context_frames` | `INT` | 2 to 1000 |
| Required | `context_stride` | `INT` | 4 to 100 |
| Required | `context_overlap` | `INT` | 4 to 100 |
| Required | `freenoise` | `BOOLEAN` | Boolean |
| Required | `verbose` | `BOOLEAN` | Boolean |
| Optional | `fuse_method` | `COMBO` | Dropdown |
| Optional | `reference_latent` | `LATENT` | Latent samples |
| Output 1 | `context_options` | `WANVIDCONTEXT` | — |

<a name="node-63"></a>

### WanVideo Control Embeds

Workflow ID `WanVideoControlEmbeds` · Menu `WanVideoWrapper`

![WanVideo Control Embeds · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `latents` | `LATENT` | Latent samples |
| Optional | `fun_ref_image` | `LATENT` | Latent samples |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-64"></a>

### WanVideo Controlnet Apply

Workflow ID `WanVideoControlnet` · Menu `WanVideoWrapper`

![WanVideo Controlnet Apply · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `WANVIDEOMODEL` | — |
| Required | `controlnet` | `WANVIDEOCONTROLNET` | — |
| Required | `control_images` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `control_stride` | `INT` | 1 to 8 |
| Required | `control_start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `control_end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-65"></a>

### WanVideo Controlnet Loader

Workflow ID `WanVideoControlnetLoader` · Menu `WanVideoWrapper`

![WanVideo Controlnet Loader · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `base_precision` | `COMBO` | Dropdown |
| Required | `quantization` | `COMBO` | Dropdown |
| Required | `load_device` | `COMBO` | Dropdown |
| Output 1 | `controlnet` | `WANVIDEOCONTROLNET` | — |

<a name="node-66"></a>

### WanVideo Decode

Workflow ID `WanVideoDecode` · Menu `WanVideoWrapper`

![WanVideo Decode · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `WANVAE` | — |
| Required | `samples` | `LATENT` | Latent samples |
| Required | `enable_vae_tiling` | `BOOLEAN` | Boolean |
| Required | `tile_x` | `INT` | 40 to 2048 |
| Required | `tile_y` | `INT` | 40 to 2048 |
| Required | `tile_stride_x` | `INT` | 32 to 2040 |
| Required | `tile_stride_y` | `INT` | 32 to 2040 |
| Optional | `normalization` | `COMBO` | Dropdown |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-67"></a>

### WanVideo Diffusion Forcing Sampler

Workflow ID `WanVideoDiffusionForcingSampler` · Menu `WanVideoWrapper`

![WanVideo Diffusion Forcing Sampler · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `WANVIDEOMODEL` | — |
| Required | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| Required | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `addnoise_condition` | `INT` | 0 to 1000 |
| Required | `fps` | `FLOAT` | 1.0 to 120.0 |
| Required | `steps` | `INT` | Integer |
| Required | `cfg` | `FLOAT` | 0.0 to 30.0 |
| Required | `shift` | `FLOAT` | 0.0 to 1000.0 |
| Required | `seed` | `INT` | Integer |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Required | `scheduler` | `COMBO` | Dropdown |
| Optional | `samples` | `LATENT` | Latent samples |
| Optional | `prefix_samples` | `LATENT` | Latent samples |
| Optional | `denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `cache_args` | `CACHEARGS` | — |
| Optional | `slg_args` | `SLGARGS` | — |
| Optional | `rope_function` | `COMBO` | Dropdown |
| Optional | `experimental_args` | `EXPERIMENTALARGS` | — |
| Optional | `unianimate_poses` | `UNIANIMATE_POSE` | — |
| Output 1 | `samples` | `LATENT` | Latent samples |

<a name="node-68"></a>

### WanVideo Draw WanMove Tracks

Workflow ID `WanVideoWanDrawWanMoveTracks` · Menu `WanVideoWrapper`

![WanVideo Draw WanMove Tracks · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `tracks` | `TRACKS` | — |
| Optional | `line_resolution` | `INT` | 4 to 64 |
| Optional | `circle_size` | `INT` | 1 to 20 |
| Optional | `opacity` | `FLOAT` | 0.0 to 1.0 |
| Optional | `line_width` | `INT` | 1 to 50 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-69"></a>

### WanVideo EasyCache

Workflow ID `WanVideoEasyCache` · Menu `WanVideoWrapper`

![WanVideo EasyCache · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `easycache_thresh` | `FLOAT` | 0.0 to 1.0 |
| Required | `start_step` | `INT` | 0 to 9999 |
| Required | `end_step` | `INT` | -1 to 9999 |
| Required | `cache_device` | `COMBO` | Dropdown |
| Output 1 | `cache_args` | `CACHEARGS` | — |

<a name="node-70"></a>

### WanVideo Empty Embeds

Workflow ID `WanVideoEmptyEmbeds` · Menu `WanVideoWrapper`

![WanVideo Empty Embeds · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 8096 |
| Required | `height` | `INT` | 64 to 8096 |
| Required | `num_frames` | `INT` | 1 to 10000 |
| Optional | `control_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Optional | `extra_latents` | `LATENT` | Latent samples |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
