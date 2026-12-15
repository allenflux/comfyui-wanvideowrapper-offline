# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [WanVideo ImageToVideo Encode](#node-81) | `WanVideoImageToVideoEncode` | 7 / 12 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Latent ReScale](#node-82) | `WanVideoLatentReScale` | 2 / 0 | `LATENT` |
| [WanVideo Long I2V Multi/InfiniteTalk](#node-83) | `WanVideoImageToVideoMultiTalk` | 7 / 5 | `WANVIDIMAGE_EMBEDS` · `STRING` |
| [WanVideo Long SkyReelsV3 A2V](#node-84) | `WanVideoImageToVideoSkyreelsv3_audio` | 9 / 4 | `WANVIDIMAGE_EMBEDS` · `STRING` |
| [WanVideo Loop Args](#node-85) | `WanVideoLoopArgs` | 3 / 0 | `LOOPARGS` |
| [WanVideo Lora Block Edit](#node-86) | `WanVideoLoraBlockEdit` | 40 / 1 | `SELECTEDBLOCKS` |
| [WanVideo Lora Select](#node-87) | `WanVideoLoraSelect` | 2 / 4 | `WANVIDLORA` |
| [WanVideo Lora Select By Name](#node-88) | `WanVideoLoraSelectByName` | 2 / 4 | `WANVIDLORA` |
| [WanVideo Lora Select Multi](#node-89) | `WanVideoLoraSelectMulti` | 10 / 4 | `WANVIDLORA` |
| [WanVideo MagCache](#node-90) | `WanVideoMagCache` | 5 / 0 | `CACHEARGS` |

<a name="node-81"></a>

### WanVideo ImageToVideo Encode

Workflow ID `WanVideoImageToVideoEncode` · Menu `WanVideoWrapper`

![WanVideo ImageToVideo Encode · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 8096 |
| Required | `height` | `INT` | 64 to 8096 |
| Required | `num_frames` | `INT` | 1 to 10000 |
| Required | `noise_aug_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_latent_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `end_latent_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Optional | `vae` | `WANVAE` | — |
| Optional | `clip_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| Optional | `start_image` | `IMAGE` | Image batch |
| Optional | `end_image` | `IMAGE` | Image batch |
| Optional | `control_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Optional | `fun_or_fl2v_model` | `BOOLEAN` | Boolean |
| Optional | `temporal_mask` | `MASK` | Mask |
| Optional | `extra_latents` | `LATENT` | Latent samples |
| Optional | `tiled_vae` | `BOOLEAN` | Boolean |
| Optional | `add_cond_latents` | `ADD_COND_LATENTS` | — |
| Optional | `augment_empty_frames` | `FLOAT` | 0.0 to 10.0 |
| Optional | `empty_frame_pad_image` | `IMAGE` | Image batch |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-82"></a>

### WanVideo Latent ReScale

Workflow ID `WanVideoLatentReScale` · Menu `WanVideoWrapper`

![WanVideo Latent ReScale · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `direction` | `COMBO` | `comfy_to_wrapper` / `wrapper_to_comfy` |
| Output 1 | `samples` | `LATENT` | Latent samples |

<a name="node-83"></a>

### WanVideo Long I2V Multi/InfiniteTalk

Workflow ID `WanVideoImageToVideoMultiTalk` · Menu `WanVideoWrapper`

![WanVideo Long I2V Multi/InfiniteTalk · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `WANVAE` | — |
| Required | `width` | `INT` | 64 to 2048 |
| Required | `height` | `INT` | 64 to 29048 |
| Required | `frame_window_size` | `INT` | 1 to 10000 |
| Required | `motion_frame` | `INT` | 1 to 10000 |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Required | `colormatch` | `COMBO` | Dropdown |
| Optional | `start_image` | `IMAGE` | Image batch |
| Optional | `tiled_vae` | `BOOLEAN` | Boolean |
| Optional | `clip_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| Optional | `mode` | `COMBO` | `auto` / `multitalk` / `infinitetalk` |
| Optional | `output_path` | `STRING` | Text |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Output 2 | `output_path` | `STRING` | Text |

<a name="node-84"></a>

### WanVideo Long SkyReelsV3 A2V

Workflow ID `WanVideoImageToVideoSkyreelsv3_audio` · Menu `WanVideoWrapper`

![WanVideo Long SkyReelsV3 A2V · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `WANVAE` | — |
| Required | `width` | `INT` | 64 to 2048 |
| Required | `height` | `INT` | 64 to 29048 |
| Required | `frame_window_size` | `INT` | 1 to 10000 |
| Required | `motion_frame` | `INT` | 1 to 10000 |
| Required | `drop_frames` | `INT` | 0 to 10000 |
| Required | `tiled_vae` | `BOOLEAN` | Boolean |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Required | `colormatch` | `COMBO` | Dropdown |
| Optional | `start_image` | `IMAGE` | Image batch |
| Optional | `reference_video` | `IMAGE` | Image batch |
| Optional | `clip_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| Optional | `output_path` | `STRING` | Text |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Output 2 | `output_path` | `STRING` | Text |

<a name="node-85"></a>

### WanVideo Loop Args

Workflow ID `WanVideoLoopArgs` · Menu `WanVideoWrapper`

![WanVideo Loop Args · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `shift_skip` | `INT` | Integer |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `loop_args` | `LOOPARGS` | — |

<a name="node-86"></a>

### WanVideo Lora Block Edit

Workflow ID `WanVideoLoraBlockEdit` · Menu `WanVideoWrapper`

![WanVideo Lora Block Edit · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `blocks.0.` | `BOOLEAN` | Boolean |
| Required | `blocks.1.` | `BOOLEAN` | Boolean |
| Required | `blocks.2.` | `BOOLEAN` | Boolean |
| Required | `blocks.3.` | `BOOLEAN` | Boolean |
| Required | `blocks.4.` | `BOOLEAN` | Boolean |
| Required | `blocks.5.` | `BOOLEAN` | Boolean |
| Required | `blocks.6.` | `BOOLEAN` | Boolean |
| Required | `blocks.7.` | `BOOLEAN` | Boolean |
| Required | `blocks.8.` | `BOOLEAN` | Boolean |
| Required | `blocks.9.` | `BOOLEAN` | Boolean |
| Required | `blocks.10.` | `BOOLEAN` | Boolean |
| Required | `blocks.11.` | `BOOLEAN` | Boolean |
| Required | `blocks.12.` | `BOOLEAN` | Boolean |
| Required | `blocks.13.` | `BOOLEAN` | Boolean |
| Required | `blocks.14.` | `BOOLEAN` | Boolean |
| Required | `blocks.15.` | `BOOLEAN` | Boolean |
| Required | `blocks.16.` | `BOOLEAN` | Boolean |
| Required | `blocks.17.` | `BOOLEAN` | Boolean |
| Required | `blocks.18.` | `BOOLEAN` | Boolean |
| Required | `blocks.19.` | `BOOLEAN` | Boolean |
| Required | `blocks.20.` | `BOOLEAN` | Boolean |
| Required | `blocks.21.` | `BOOLEAN` | Boolean |
| Required | `blocks.22.` | `BOOLEAN` | Boolean |
| Required | `blocks.23.` | `BOOLEAN` | Boolean |
| Required | `blocks.24.` | `BOOLEAN` | Boolean |
| Required | `blocks.25.` | `BOOLEAN` | Boolean |
| Required | `blocks.26.` | `BOOLEAN` | Boolean |
| Required | `blocks.27.` | `BOOLEAN` | Boolean |
| Required | `blocks.28.` | `BOOLEAN` | Boolean |
| Required | `blocks.29.` | `BOOLEAN` | Boolean |
| Required | `blocks.30.` | `BOOLEAN` | Boolean |
| Required | `blocks.31.` | `BOOLEAN` | Boolean |
| Required | `blocks.32.` | `BOOLEAN` | Boolean |
| Required | `blocks.33.` | `BOOLEAN` | Boolean |
| Required | `blocks.34.` | `BOOLEAN` | Boolean |
| Required | `blocks.35.` | `BOOLEAN` | Boolean |
| Required | `blocks.36.` | `BOOLEAN` | Boolean |
| Required | `blocks.37.` | `BOOLEAN` | Boolean |
| Required | `blocks.38.` | `BOOLEAN` | Boolean |
| Required | `blocks.39.` | `BOOLEAN` | Boolean |
| Optional | `layer_filter` | `STRING` | Text |
| Output 1 | `blocks` | `SELECTEDBLOCKS` | — |

<a name="node-87"></a>

### WanVideo Lora Select

Workflow ID `WanVideoLoraSelect` · Menu `WanVideoWrapper`

![WanVideo Lora Select · wiring diagram](../docs-cn/art/node-087.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora` | `COMBO` | Dropdown |
| Required | `strength` | `FLOAT` | -1000.0 to 1000.0 |
| Optional | `prev_lora` | `WANVIDLORA` | — |
| Optional | `blocks` | `SELECTEDBLOCKS` | — |
| Optional | `low_mem_load` | `BOOLEAN` | Boolean |
| Optional | `merge_loras` | `BOOLEAN` | Boolean |
| Output 1 | `lora` | `WANVIDLORA` | — |

<a name="node-88"></a>

### WanVideo Lora Select By Name

Workflow ID `WanVideoLoraSelectByName` · Menu `WanVideoWrapper`

![WanVideo Lora Select By Name · wiring diagram](../docs-cn/art/node-088.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_name` | `STRING` | Text |
| Required | `strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `prev_lora` | `WANVIDLORA` | — |
| Optional | `blocks` | `SELECTEDBLOCKS` | — |
| Optional | `low_mem_load` | `BOOLEAN` | Boolean |
| Optional | `merge_loras` | `BOOLEAN` | Boolean |
| Output 1 | `lora` | `WANVIDLORA` | — |

<a name="node-89"></a>

### WanVideo Lora Select Multi

Workflow ID `WanVideoLoraSelectMulti` · Menu `WanVideoWrapper`

![WanVideo Lora Select Multi · wiring diagram](../docs-cn/art/node-089.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_0` | `COMBO` | Dropdown |
| Required | `strength_0` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_1` | `COMBO` | Dropdown |
| Required | `strength_1` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_2` | `COMBO` | Dropdown |
| Required | `strength_2` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_3` | `COMBO` | Dropdown |
| Required | `strength_3` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_4` | `COMBO` | Dropdown |
| Required | `strength_4` | `FLOAT` | -10.0 to 10.0 |
| Optional | `prev_lora` | `WANVIDLORA` | — |
| Optional | `blocks` | `SELECTEDBLOCKS` | — |
| Optional | `low_mem_load` | `BOOLEAN` | Boolean |
| Optional | `merge_loras` | `BOOLEAN` | Boolean |
| Output 1 | `lora` | `WANVIDLORA` | — |

<a name="node-90"></a>

### WanVideo MagCache

Workflow ID `WanVideoMagCache` · Menu `WanVideoWrapper`

![WanVideo MagCache · wiring diagram](../docs-cn/art/node-090.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `magcache_thresh` | `FLOAT` | 0.0 to 0.3 |
| Required | `magcache_K` | `INT` | 0 to 6 |
| Required | `start_step` | `INT` | 0 to 9999 |
| Required | `end_step` | `INT` | -1 to 9999 |
| Required | `cache_device` | `COMBO` | Dropdown |
| Output 1 | `cache_args` | `CACHEARGS` | — |

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)
