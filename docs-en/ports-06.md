# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [WanVideo Add WanMove Tracks](#node-51) | `WanVideoAddWanMoveTracks` | 2 / 3 | `WANVIDIMAGE_EMBEDS` · `TRACKS` |
| [WanVideo Animate Embeds](#node-52) | `WanVideoAnimateEmbeds` | 9 / 8 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Apply NAG](#node-53) | `WanVideoApplyNAG` | 5 / 1 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo ATI Comfy](#node-54) | `WanVideoATI_comfy` | 6 / 0 | `MODEL` |
| [WanVideo ATI Tracks](#node-55) | `WanVideoATITracks` | 8 / 0 | `WANVIDEOMODEL` |
| [WanVideo ATI Tracks Visualize](#node-56) | `WanVideoATITracksVisualize` | 5 / 0 | `IMAGE` |
| [WanVideo Block List](#node-57) | `WanVideoBlockList` | 1 / 0 | `INT` |
| [WanVideo Block Swap](#node-58) | `WanVideoBlockSwap` | 3 / 4 | `BLOCKSWAPARGS` |
| [WanVideo CLIP Text Encoder Loader](#node-59) | `LoadWanVideoClipTextEncoder` | 2 / 1 | `CLIP_VISION` |
| [WanVideo ClipVision Encode](#node-60) | `WanVideoClipVisionEncode` | 7 / 4 | `WANVIDIMAGE_CLIPEMBEDS` |

<a name="node-51"></a>

### WanVideo Add WanMove Tracks

Workflow ID `WanVideoAddWanMoveTracks` · Menu `WanVideoWrapper`

![WanVideo Add WanMove Tracks · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `track_mask` | `MASK` | Mask |
| Optional | `track_coords` | `STRING` | Connected input |
| Optional | `tracks` | `TRACKS` | — |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Output 2 | `tracks` | `TRACKS` | — |

<a name="node-52"></a>

### WanVideo Animate Embeds

Workflow ID `WanVideoAnimateEmbeds` · Menu `WanVideoWrapper`

![WanVideo Animate Embeds · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `WANVAE` | — |
| Required | `width` | `INT` | 64 to 8096 |
| Required | `height` | `INT` | 64 to 8096 |
| Required | `num_frames` | `INT` | 1 to 10000 |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Required | `frame_window_size` | `INT` | 1 to 10000 |
| Required | `colormatch` | `COMBO` | Dropdown |
| Required | `pose_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `face_strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `clip_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| Optional | `ref_images` | `IMAGE` | Image batch |
| Optional | `pose_images` | `IMAGE` | Image batch |
| Optional | `face_images` | `IMAGE` | Image batch |
| Optional | `bg_images` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Optional | `start_ref_image` | `IMAGE` | Image batch |
| Optional | `tiled_vae` | `BOOLEAN` | Boolean |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-53"></a>

### WanVideo Apply NAG

Workflow ID `WanVideoApplyNAG` · Menu `WanVideoWrapper`

![WanVideo Apply NAG · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| Required | `nag_text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| Required | `nag_scale` | `FLOAT` | 0.0 to 100.0 |
| Required | `nag_tau` | `FLOAT` | 0.0 to 10.0 |
| Required | `nag_alpha` | `FLOAT` | 0.0 to 1.0 |
| Optional | `inplace` | `BOOLEAN` | Boolean |
| Output 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |

<a name="node-54"></a>

### WanVideo ATI Comfy

Workflow ID `WanVideoATI_comfy` · Menu `WanVideoWrapper`

![WanVideo ATI Comfy · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `width` | `INT` | 64 to 2048 |
| Required | `height` | `INT` | 64 to 29048 |
| Required | `tracks` | `STRING` | Text |
| Required | `temperature` | `FLOAT` | 0.0 to 1000.0 |
| Required | `topk` | `INT` | 1 to 10 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-55"></a>

### WanVideo ATI Tracks

Workflow ID `WanVideoATITracks` · Menu `WanVideoWrapper`

![WanVideo ATI Tracks · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `WANVIDEOMODEL` | — |
| Required | `tracks` | `STRING` | Text |
| Required | `width` | `INT` | 64 to 2048 |
| Required | `height` | `INT` | 64 to 29048 |
| Required | `temperature` | `FLOAT` | 0.0 to 1000.0 |
| Required | `topk` | `INT` | 1 to 10 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-56"></a>

### WanVideo ATI Tracks Visualize

Workflow ID `WanVideoATITracksVisualize` · Menu `WanVideoWrapper`

![WanVideo ATI Tracks Visualize · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `tracks` | `STRING` | Text |
| Required | `min_radius` | `INT` | 0 to 100 |
| Required | `max_radius` | `INT` | 0 to 100 |
| Required | `max_retain` | `INT` | 0 to 100 |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-57"></a>

### WanVideo Block List

Workflow ID `WanVideoBlockList` · Menu `WanVideoWrapper`

![WanVideo Block List · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `blocks` | `STRING` | Text |
| Output 1 | `block_list` | `INT` | Integer |

<a name="node-58"></a>

### WanVideo Block Swap

Workflow ID `WanVideoBlockSwap` · Menu `WanVideoWrapper`

![WanVideo Block Swap · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `blocks_to_swap` | `INT` | 0 to 48 |
| Required | `offload_img_emb` | `BOOLEAN` | Boolean |
| Required | `offload_txt_emb` | `BOOLEAN` | Boolean |
| Optional | `use_non_blocking` | `BOOLEAN` | Boolean |
| Optional | `vace_blocks_to_swap` | `INT` | 0 to 15 |
| Optional | `prefetch_blocks` | `INT` | 0 to 40 |
| Optional | `block_swap_debug` | `BOOLEAN` | Boolean |
| Output 1 | `block_swap_args` | `BLOCKSWAPARGS` | — |

<a name="node-59"></a>

### WanVideo CLIP Text Encoder Loader

Workflow ID `LoadWanVideoClipTextEncoder` · Menu `WanVideoWrapper`

![WanVideo CLIP Text Encoder Loader · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | `fp16` / `fp32` / `bf16` |
| Optional | `load_device` | `COMBO` | Dropdown |
| Output 1 | `wan_clip_vision` | `CLIP_VISION` | — |

<a name="node-60"></a>

### WanVideo ClipVision Encode

Workflow ID `WanVideoClipVisionEncode` · Menu `WanVideoWrapper`

![WanVideo ClipVision Encode · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_vision` | `CLIP_VISION` | — |
| Required | `image_1` | `IMAGE` | Image batch |
| Required | `strength_1` | `FLOAT` | 0.0 to 10.0 |
| Required | `strength_2` | `FLOAT` | 0.0 to 10.0 |
| Required | `crop` | `COMBO` | Dropdown |
| Required | `combine_embeds` | `COMBO` | Dropdown |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Optional | `image_2` | `IMAGE` | Image batch |
| Optional | `negative_image` | `IMAGE` | Image batch |
| Optional | `tiles` | `INT` | 0 to 16 |
| Optional | `ratio` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
