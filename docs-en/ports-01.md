# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Face Mask From Pose Keypoints](#node-1) | `FaceMaskFromPoseKeypoints` | 2 / 0 | `MASK` |
| [Draw Gaussian Noise On Image](#node-2) | `DrawGaussianNoiseOnImage` | 2 / 2 | `IMAGE` |
| [(Down)load Wav2Vec Model](#node-3) | `DownloadAndLoadWav2VecModel` | 3 / 0 | `WAV2VECMODEL` |
| [(Download)Load NLF Model](#node-4) | `DownloadAndLoadNLFModel` | 1 / 1 | `NLFMODEL` |
| [Create CFG Schedule Float List](#node-5) | `CreateCFGScheduleFloatList` | 6 / 0 | `FLOAT` |
| [Create Schedule Float List](#node-6) | `CreateScheduleFloatList` | 7 / 0 | `FLOAT` |
| [Draw ArcFace Landmarks](#node-7) | `DrawArcFaceLandmarks` | 2 / 1 | `IMAGE` |
| [Draw NLF Poses](#node-8) | `DrawNLFPoses` | 3 / 3 | `IMAGE` |
| [Dummy Comfy Wan Model Object](#node-9) | `DummyComfyWanModelObject` | 1 / 0 | `MODEL` |
| [Extract Start Frames For Continuations](#node-10) | `ExtractStartFramesForContinuations` | 2 / 0 | `IMAGE` |

<a name="node-1"></a>

### Face Mask From Pose Keypoints

Workflow ID `FaceMaskFromPoseKeypoints` · Menu `ControlNet Preprocessors/Pose Keypoint Postprocess`

![Face Mask From Pose Keypoints · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pose_kps` | `POSE_KEYPOINT` | — |
| Required | `person_index` | `INT` | 0 to 100 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-2"></a>

### Draw Gaussian Noise On Image

Workflow ID `DrawGaussianNoiseOnImage` · Menu `KJNodes/masking`

![Draw Gaussian Noise On Image · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Optional | `device` | `COMBO` | `cpu` / `gpu` |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-3"></a>

### (Down)load Wav2Vec Model

Workflow ID `DownloadAndLoadWav2VecModel` · Menu `WanVideoWrapper`

![(Down)load Wav2Vec Model · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `base_precision` | `COMBO` | Dropdown |
| Required | `load_device` | `COMBO` | Dropdown |
| Output 1 | `wav2vec_model` | `WAV2VECMODEL` | — |

<a name="node-4"></a>

### (Download)Load NLF Model

Workflow ID `DownloadAndLoadNLFModel` · Menu `WanVideoWrapper`

![(Download)Load NLF Model · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `url` | `COMBO` | Dropdown |
| Optional | `warmup` | `BOOLEAN` | Boolean |
| Output 1 | `nlf_model` | `NLFMODEL` | — |

<a name="node-5"></a>

### Create CFG Schedule Float List

Workflow ID `CreateCFGScheduleFloatList` · Menu `WanVideoWrapper`

![Create CFG Schedule Float List · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 2 to 1000 |
| Required | `cfg_scale_start` | `FLOAT` | 0.0 to 30.0 |
| Required | `cfg_scale_end` | `FLOAT` | 0.0 to 30.0 |
| Required | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `float_list` | `FLOAT` | Float |

<a name="node-6"></a>

### Create Schedule Float List

Workflow ID `CreateScheduleFloatList` · Menu `WanVideoWrapper`

![Create Schedule Float List · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 2 to 1000 |
| Required | `start_value` | `FLOAT` | 0.0 to 100.0 |
| Required | `end_value` | `FLOAT` | 0.0 to 100.0 |
| Required | `default_value` | `FLOAT` | 0.0 to 1000.0 |
| Required | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `float_list` | `FLOAT` | Float |

<a name="node-7"></a>

### Draw ArcFace Landmarks

Workflow ID `DrawArcFaceLandmarks` · Menu `WanVideoWrapper`

![Draw ArcFace Landmarks · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lynx_face_embeds` | `LYNXIP` | — |
| Required | `image` | `IMAGE` | Image batch |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `landmarked_image` | `IMAGE` | Image batch |

<a name="node-8"></a>

### Draw NLF Poses

Workflow ID `DrawNLFPoses` · Menu `WanVideoWrapper`

![Draw NLF Poses · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `poses` | `NLFPRED` | — |
| Required | `width` | `INT` | Integer |
| Required | `height` | `INT` | Integer |
| Optional | `stick_width` | `FLOAT` | 0.0 to 1000.0 |
| Optional | `point_radius` | `INT` | 1 to 10 |
| Optional | `style` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-9"></a>

### Dummy Comfy Wan Model Object

Workflow ID `DummyComfyWanModelObject` · Menu `WanVideoWrapper`

![Dummy Comfy Wan Model Object · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `shift` | `FLOAT` | -100.0 to 100.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-10"></a>

### Extract Start Frames For Continuations

Workflow ID `ExtractStartFramesForContinuations` · Menu `WanVideoWrapper`

![Extract Start Frames For Continuations · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_video_frames` | `IMAGE` | Image batch |
| Required | `num_frames` | `INT` | 1 to 1024 |
| Output 1 | `start_frames` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Next](ports-02.md)
