# WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `FaceMaskFromPoseKeypoints`　·　菜单 `ControlNet Preprocessors/Pose Keypoint Postprocess`

![Face Mask From Pose Keypoints · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pose_kps` | `POSE_KEYPOINT` | — |
| 必填 | `person_index` | `INT` | 0 ～ 100 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-2"></a>

### Draw Gaussian Noise On Image

工作流标识 `DrawGaussianNoiseOnImage`　·　菜单 `KJNodes/masking`

![Draw Gaussian Noise On Image · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 可选 | `device` | `COMBO` | `cpu` / `gpu` |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-3"></a>

### (Down)load Wav2Vec Model

工作流标识 `DownloadAndLoadWav2VecModel`　·　菜单 `WanVideoWrapper`

![(Down)load Wav2Vec Model · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `base_precision` | `COMBO` | 下拉选项 |
| 必填 | `load_device` | `COMBO` | 下拉选项 |
| 输出 1 | `wav2vec_model` | `WAV2VECMODEL` | — |

<a name="node-4"></a>

### (Download)Load NLF Model

工作流标识 `DownloadAndLoadNLFModel`　·　菜单 `WanVideoWrapper`

![(Download)Load NLF Model · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `url` | `COMBO` | 下拉选项 |
| 可选 | `warmup` | `BOOLEAN` | 布尔值 |
| 输出 1 | `nlf_model` | `NLFMODEL` | — |

<a name="node-5"></a>

### Create CFG Schedule Float List

工作流标识 `CreateCFGScheduleFloatList`　·　菜单 `WanVideoWrapper`

![Create CFG Schedule Float List · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 2 ～ 1000 |
| 必填 | `cfg_scale_start` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `cfg_scale_end` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `float_list` | `FLOAT` | 浮点数 |

<a name="node-6"></a>

### Create Schedule Float List

工作流标识 `CreateScheduleFloatList`　·　菜单 `WanVideoWrapper`

![Create Schedule Float List · 接线图](art/node-006.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 2 ～ 1000 |
| 必填 | `start_value` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `end_value` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `default_value` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `float_list` | `FLOAT` | 浮点数 |

<a name="node-7"></a>

### Draw ArcFace Landmarks

工作流标识 `DrawArcFaceLandmarks`　·　菜单 `WanVideoWrapper`

![Draw ArcFace Landmarks · 接线图](art/node-007.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lynx_face_embeds` | `LYNXIP` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `landmarked_image` | `IMAGE` | 图像批次 |

<a name="node-8"></a>

### Draw NLF Poses

工作流标识 `DrawNLFPoses`　·　菜单 `WanVideoWrapper`

![Draw NLF Poses · 接线图](art/node-008.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `poses` | `NLFPRED` | — |
| 必填 | `width` | `INT` | 整数 |
| 必填 | `height` | `INT` | 整数 |
| 可选 | `stick_width` | `FLOAT` | 0.0 ～ 1000.0 |
| 可选 | `point_radius` | `INT` | 1 ～ 10 |
| 可选 | `style` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-9"></a>

### Dummy Comfy Wan Model Object

工作流标识 `DummyComfyWanModelObject`　·　菜单 `WanVideoWrapper`

![Dummy Comfy Wan Model Object · 接线图](art/node-009.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `shift` | `FLOAT` | -100.0 ～ 100.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-10"></a>

### Extract Start Frames For Continuations

工作流标识 `ExtractStartFramesForContinuations`　·　菜单 `WanVideoWrapper`

![Extract Start Frames For Continuations · 接线图](art/node-010.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_video_frames` | `IMAGE` | 图像批次 |
| 必填 | `num_frames` | `INT` | 1 ～ 1024 |
| 输出 1 | `start_frames` | `IMAGE` | 图像批次 |

[返回节点索引](../readme.md#catalog)　·　[下一页](ports-02.md)
