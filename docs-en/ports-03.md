# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MTV Crafter Encode Poses](#node-21) | `MTVCrafterEncodePoses` | 2 / 0 | `MTVCRAFTERMOTION` · `NLFPRED` |
| [Multi/InfiniteTalk Model Loader](#node-22) | `MultiTalkModelLoader` | 1 / 0 | `MULTITALKMODEL` |
| [Multi/InfiniteTalk Wav2vec2 Embeds](#node-23) | `MultiTalkWav2VecEmbeds` | 8 / 6 | `MULTITALK_EMBEDS` · `AUDIO` · `INT` |
| [MultiTalk Silent Embeds](#node-24) | `MultiTalkSilentEmbeds` | 1 / 0 | `MULTITALK_EMBEDS` |
| [NLF Predict](#node-25) | `NLFPredict` | 2 / 1 | `NLFPRED` · `BBOX` |
| [Normalize Audio Loudness](#node-26) | `NormalizeAudioLoudness` | 2 / 0 | `AUDIO` |
| [Qwen Loader](#node-27) | `QwenLoader` | 3 / 0 | `QWENMODEL` |
| [ReCamMaster Pose Visualizer](#node-28) | `ReCamMasterPoseVisualizer` | 5 / 0 | `IMAGE` |
| [TextImageEncodeQwenVL](#node-29) | `TextImageEncodeQwenVL` | 2 / 1 | `QWENVL_EMBEDS` |
| [Wan Video Prompt Extender](#node-30) | `WanVideoPromptExtender` | 5 / 3 | `STRING` |

<a name="node-21"></a>

### MTV Crafter Encode Poses

Workflow ID `MTVCrafterEncodePoses` · Menu `WanVideoWrapper`

![MTV Crafter Encode Poses · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vqvae` | `VQVAE` | — |
| Required | `poses` | `NLFPRED` | — |
| Output 1 | `mtvcrafter_motion` | `MTVCRAFTERMOTION` | — |
| Output 2 | `pose_results` | `NLFPRED` | — |

<a name="node-22"></a>

### Multi/InfiniteTalk Model Loader

Workflow ID `MultiTalkModelLoader` · Menu `WanVideoWrapper`

![Multi/InfiniteTalk Model Loader · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Output 1 | `model` | `MULTITALKMODEL` | — |

<a name="node-23"></a>

### Multi/InfiniteTalk Wav2vec2 Embeds

Workflow ID `MultiTalkWav2VecEmbeds` · Menu `WanVideoWrapper`

![Multi/InfiniteTalk Wav2vec2 Embeds · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `wav2vec_model` | `WAV2VECMODEL` | — |
| Required | `audio_1` | `AUDIO` | Audio |
| Required | `normalize_loudness` | `BOOLEAN` | Boolean |
| Required | `num_frames` | `INT` | 1 to 10000 |
| Required | `fps` | `FLOAT` | 1.0 to 60.0 |
| Required | `audio_scale` | `FLOAT` | 0.0 to 100.0 |
| Required | `audio_cfg_scale` | `FLOAT` | 0.0 to 100.0 |
| Required | `multi_audio_type` | `COMBO` | Dropdown |
| Optional | `audio_2` | `AUDIO` | Audio |
| Optional | `audio_3` | `AUDIO` | Audio |
| Optional | `audio_4` | `AUDIO` | Audio |
| Optional | `ref_target_masks` | `MASK` | Mask |
| Optional | `add_noise_floor` | `BOOLEAN` | Boolean |
| Optional | `smooth_transients` | `BOOLEAN` | Boolean |
| Output 1 | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `num_frames` | `INT` | Integer |

<a name="node-24"></a>

### MultiTalk Silent Embeds

Workflow ID `MultiTalkSilentEmbeds` · Menu `WanVideoWrapper`

![MultiTalk Silent Embeds · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `num_frames` | `INT` | 1 to 10000 |
| Output 1 | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |

<a name="node-25"></a>

### NLF Predict

Workflow ID `NLFPredict` · Menu `WanVideoWrapper`

![NLF Predict · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `NLFMODEL` | — |
| Required | `images` | `IMAGE` | Image batch |
| Optional | `per_batch` | `INT` | -1 to 10000 |
| Output 1 | `pose_results` | `NLFPRED` | — |
| Output 2 | `bboxes` | `BBOX` | — |

<a name="node-26"></a>

### Normalize Audio Loudness

Workflow ID `NormalizeAudioLoudness` · Menu `WanVideoWrapper`

![Normalize Audio Loudness · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `lufs` | `FLOAT` | -100.0 to 0.0 |
| Output 1 | `audio` | `AUDIO` | Audio |

<a name="node-27"></a>

### Qwen Loader

Workflow ID `QwenLoader` · Menu `WanVideoWrapper`

![Qwen Loader · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `load_device` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | `fp16` / `bf16` / `fp32` |
| Output 1 | `QWENMODEL` | `QWENMODEL` | — |

<a name="node-28"></a>

### ReCamMaster Pose Visualizer

Workflow ID `ReCamMasterPoseVisualizer` · Menu `WanVideoWrapper`

![ReCamMaster Pose Visualizer · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `camera_poses` | `CAMERAPOSES` | — |
| Required | `base_xval` | `FLOAT` | 0 to 100 |
| Required | `zval` | `FLOAT` | 0 to 100 |
| Required | `scale` | `FLOAT` | 0.01 to 10.0 |
| Required | `arrow_length` | `FLOAT` | 0 to 100 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-29"></a>

### TextImageEncodeQwenVL

Workflow ID `TextImageEncodeQwenVL` · Menu `WanVideoWrapper`

![TextImageEncodeQwenVL · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `prompt` | `STRING` | Text |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `qwenvl_embeds` | `QWENVL_EMBEDS` | — |

<a name="node-30"></a>

### Wan Video Prompt Extender

Workflow ID `WanVideoPromptExtender` · Menu `WanVideoWrapper`

![Wan Video Prompt Extender · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `qwen` | `QWENMODEL` | — |
| Required | `prompt` | `STRING` | Text |
| Required | `max_new_tokens` | `INT` | 1 to 2048 |
| Required | `device` | `COMBO` | `gpu` / `cpu` |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Optional | `system_prompt` | `COMBO` | Dropdown |
| Optional | `custom_system_prompt` | `STRING` | Connected input |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `STRING` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
