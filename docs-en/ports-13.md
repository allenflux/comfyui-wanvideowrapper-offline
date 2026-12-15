# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [WanVideo Tiny VAE Loader](#node-121) | `WanVideoTinyVAELoader` | 1 / 2 | `WANVAE` |
| [WanVideo Torch Compile Settings](#node-122) | `WanVideoTorchCompileSettings` | 6 / 3 | `WANCOMPILEARGS` |
| [WanVideo UltraVico Settings](#node-123) | `WanVideoUltraVicoSettings` | 2 / 0 | `WANVIDEOMODEL` |
| [WanVideo Uni3C Controlnet Loader](#node-124) | `WanVideoUni3C_ControlnetLoader` | 5 / 1 | `WANVIDEOCONTROLNET` |
| [WanVideo Uni3C Embeds](#node-125) | `WanVideoUni3C_embeds` | 4 / 3 | `UNI3C_EMBEDS` |
| [WanVideo UniAnimate DWPose Detector](#node-126) | `WanVideoUniAnimateDWPoseDetector` | 11 / 1 | `IMAGE` |
| [WanVideo UniAnimate Pose Input](#node-127) | `WanVideoUniAnimatePoseInput` | 4 / 1 | `UNIANIMATE_POSE` |
| [WanVideo UniLumos Embeds](#node-128) | `WanVideoUniLumosEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo VACE Encode](#node-129) | `WanVideoVACEEncode` | 7 / 5 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo VACE Module Select](#node-130) | `WanVideoVACEModelSelect` | 1 / 0 | `VACEPATH` |

<a name="node-121"></a>

### WanVideo Tiny VAE Loader

Workflow ID `WanVideoTinyVAELoader` · Menu `WanVideoWrapper`

![WanVideo Tiny VAE Loader · wiring diagram](../docs-cn/art/node-121.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Optional | `precision` | `COMBO` | `fp16` / `fp32` / `bf16` |
| Optional | `parallel` | `BOOLEAN` | Boolean |
| Output 1 | `vae` | `WANVAE` | — |

<a name="node-122"></a>

### WanVideo Torch Compile Settings

Workflow ID `WanVideoTorchCompileSettings` · Menu `WanVideoWrapper`

![WanVideo Torch Compile Settings · wiring diagram](../docs-cn/art/node-122.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `backend` | `COMBO` | Dropdown |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `dynamic` | `BOOLEAN` | Boolean |
| Required | `dynamo_cache_size_limit` | `INT` | 0 to 1024 |
| Required | `compile_transformer_blocks_only` | `BOOLEAN` | Boolean |
| Optional | `dynamo_recompile_limit` | `INT` | 0 to 1024 |
| Optional | `force_parameter_static_shapes` | `BOOLEAN` | Boolean |
| Optional | `allow_unmerged_lora_compile` | `BOOLEAN` | Boolean |
| Output 1 | `torch_compile_args` | `WANCOMPILEARGS` | — |

<a name="node-123"></a>

### WanVideo UltraVico Settings

Workflow ID `WanVideoUltraVicoSettings` · Menu `WanVideoWrapper`

![WanVideo UltraVico Settings · wiring diagram](../docs-cn/art/node-123.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `WANVIDEOMODEL` | — |
| Required | `alpha` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-124"></a>

### WanVideo Uni3C Controlnet Loader

Workflow ID `WanVideoUni3C_ControlnetLoader` · Menu `WanVideoWrapper`

![WanVideo Uni3C Controlnet Loader · wiring diagram](../docs-cn/art/node-124.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `base_precision` | `COMBO` | Dropdown |
| Required | `quantization` | `COMBO` | Dropdown |
| Required | `load_device` | `COMBO` | Dropdown |
| Required | `attention_mode` | `COMBO` | Dropdown |
| Optional | `compile_args` | `WANCOMPILEARGS` | — |
| Output 1 | `controlnet` | `WANVIDEOCONTROLNET` | — |

<a name="node-125"></a>

### WanVideo Uni3C Embeds

Workflow ID `WanVideoUni3C_embeds` · Menu `WanVideoWrapper`

![WanVideo Uni3C Embeds · wiring diagram](../docs-cn/art/node-125.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `controlnet` | `WANVIDEOCONTROLNET` | — |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `render_latent` | `LATENT` | Latent samples |
| Optional | `render_mask` | `MASK` | Mask |
| Optional | `offload` | `BOOLEAN` | Boolean |
| Output 1 | `uni3c_embeds` | `UNI3C_EMBEDS` | — |

<a name="node-126"></a>

### WanVideo UniAnimate DWPose Detector

Workflow ID `WanVideoUniAnimateDWPoseDetector` · Menu `WanVideoWrapper`

![WanVideo UniAnimate DWPose Detector · wiring diagram](../docs-cn/art/node-126.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pose_images` | `IMAGE` | Image batch |
| Required | `score_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `stick_width` | `INT` | 1 to 100 |
| Required | `draw_body` | `BOOLEAN` | Boolean |
| Required | `body_keypoint_size` | `INT` | 0 to 100 |
| Required | `draw_feet` | `BOOLEAN` | Boolean |
| Required | `draw_hands` | `BOOLEAN` | Boolean |
| Required | `hand_keypoint_size` | `INT` | 0 to 100 |
| Required | `colorspace` | `COMBO` | Dropdown |
| Required | `handle_not_detected` | `COMBO` | Dropdown |
| Required | `draw_head` | `BOOLEAN` | Boolean |
| Optional | `reference_pose_image` | `IMAGE` | Image batch |
| Output 1 | `poses` | `IMAGE` | Image batch |
| Output 2 | `reference_pose` | `IMAGE` | Image batch |

<a name="node-127"></a>

### WanVideo UniAnimate Pose Input

Workflow ID `WanVideoUniAnimatePoseInput` · Menu `WanVideoWrapper`

![WanVideo UniAnimate Pose Input · wiring diagram](../docs-cn/art/node-127.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pose_images` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `reference_pose_image` | `IMAGE` | Image batch |
| Output 1 | `unianimate_poses` | `UNIANIMATE_POSE` | — |

<a name="node-128"></a>

### WanVideo UniLumos Embeds

Workflow ID `WanVideoUniLumosEmbeds` · Menu `WanVideoWrapper`

![WanVideo UniLumos Embeds · wiring diagram](../docs-cn/art/node-128.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 8096 |
| Required | `height` | `INT` | 64 to 8096 |
| Required | `num_frames` | `INT` | 1 to 10000 |
| Optional | `foreground_latents` | `LATENT` | Latent samples |
| Optional | `background_latents` | `LATENT` | Latent samples |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-129"></a>

### WanVideo VACE Encode

Workflow ID `WanVideoVACEEncode` · Menu `WanVideoWrapper`

![WanVideo VACE Encode · wiring diagram](../docs-cn/art/node-129.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `WANVAE` | — |
| Required | `width` | `INT` | 64 to 8096 |
| Required | `height` | `INT` | 64 to 8096 |
| Required | `num_frames` | `INT` | 1 to 10000 |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `vace_start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `vace_end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `input_frames` | `IMAGE` | Image batch |
| Optional | `ref_images` | `IMAGE` | Image batch |
| Optional | `input_masks` | `MASK` | Mask |
| Optional | `prev_vace_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Optional | `tiled_vae` | `BOOLEAN` | Boolean |
| Output 1 | `vace_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-130"></a>

### WanVideo VACE Module Select

Workflow ID `WanVideoVACEModelSelect` · Menu `WanVideoWrapper`

![WanVideo VACE Module Select · wiring diagram](../docs-cn/art/node-130.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vace_model` | `COMBO` | Dropdown |
| Output 1 | `extra_model` | `VACEPATH` | — |

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)
