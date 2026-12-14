# WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MTVCrafterEncodePoses`　·　菜单 `WanVideoWrapper`

![MTV Crafter Encode Poses · 接线图](art/node-021.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vqvae` | `VQVAE` | — |
| 必填 | `poses` | `NLFPRED` | — |
| 输出 1 | `mtvcrafter_motion` | `MTVCRAFTERMOTION` | — |
| 输出 2 | `pose_results` | `NLFPRED` | — |

<a name="node-22"></a>

### Multi/InfiniteTalk Model Loader

工作流标识 `MultiTalkModelLoader`　·　菜单 `WanVideoWrapper`

![Multi/InfiniteTalk Model Loader · 接线图](art/node-022.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MULTITALKMODEL` | — |

<a name="node-23"></a>

### Multi/InfiniteTalk Wav2vec2 Embeds

工作流标识 `MultiTalkWav2VecEmbeds`　·　菜单 `WanVideoWrapper`

![Multi/InfiniteTalk Wav2vec2 Embeds · 接线图](art/node-023.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `wav2vec_model` | `WAV2VECMODEL` | — |
| 必填 | `audio_1` | `AUDIO` | 音频 |
| 必填 | `normalize_loudness` | `BOOLEAN` | 布尔值 |
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 60.0 |
| 必填 | `audio_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `audio_cfg_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `multi_audio_type` | `COMBO` | 下拉选项 |
| 可选 | `audio_2` | `AUDIO` | 音频 |
| 可选 | `audio_3` | `AUDIO` | 音频 |
| 可选 | `audio_4` | `AUDIO` | 音频 |
| 可选 | `ref_target_masks` | `MASK` | 遮罩 |
| 可选 | `add_noise_floor` | `BOOLEAN` | 布尔值 |
| 可选 | `smooth_transients` | `BOOLEAN` | 布尔值 |
| 输出 1 | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `num_frames` | `INT` | 整数 |

<a name="node-24"></a>

### MultiTalk Silent Embeds

工作流标识 `MultiTalkSilentEmbeds`　·　菜单 `WanVideoWrapper`

![MultiTalk Silent Embeds · 接线图](art/node-024.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 输出 1 | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |

<a name="node-25"></a>

### NLF Predict

工作流标识 `NLFPredict`　·　菜单 `WanVideoWrapper`

![NLF Predict · 接线图](art/node-025.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `NLFMODEL` | — |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 可选 | `per_batch` | `INT` | -1 ～ 10000 |
| 输出 1 | `pose_results` | `NLFPRED` | — |
| 输出 2 | `bboxes` | `BBOX` | — |

<a name="node-26"></a>

### Normalize Audio Loudness

工作流标识 `NormalizeAudioLoudness`　·　菜单 `WanVideoWrapper`

![Normalize Audio Loudness · 接线图](art/node-026.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `lufs` | `FLOAT` | -100.0 ～ 0.0 |
| 输出 1 | `audio` | `AUDIO` | 音频 |

<a name="node-27"></a>

### Qwen Loader

工作流标识 `QwenLoader`　·　菜单 `WanVideoWrapper`

![Qwen Loader · 接线图](art/node-027.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `load_device` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | `fp16` / `bf16` / `fp32` |
| 输出 1 | `QWENMODEL` | `QWENMODEL` | — |

<a name="node-28"></a>

### ReCamMaster Pose Visualizer

工作流标识 `ReCamMasterPoseVisualizer`　·　菜单 `WanVideoWrapper`

![ReCamMaster Pose Visualizer · 接线图](art/node-028.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `camera_poses` | `CAMERAPOSES` | — |
| 必填 | `base_xval` | `FLOAT` | 0 ～ 100 |
| 必填 | `zval` | `FLOAT` | 0 ～ 100 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 10.0 |
| 必填 | `arrow_length` | `FLOAT` | 0 ～ 100 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-29"></a>

### TextImageEncodeQwenVL

工作流标识 `TextImageEncodeQwenVL`　·　菜单 `WanVideoWrapper`

![TextImageEncodeQwenVL · 接线图](art/node-029.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `prompt` | `STRING` | 文本 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `qwenvl_embeds` | `QWENVL_EMBEDS` | — |

<a name="node-30"></a>

### Wan Video Prompt Extender

工作流标识 `WanVideoPromptExtender`　·　菜单 `WanVideoWrapper`

![Wan Video Prompt Extender · 接线图](art/node-030.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `qwen` | `QWENMODEL` | — |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `max_new_tokens` | `INT` | 1 ～ 2048 |
| 必填 | `device` | `COMBO` | `gpu` / `cpu` |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 可选 | `system_prompt` | `COMBO` | 下拉选项 |
| 可选 | `custom_system_prompt` | `STRING` | 接线输入 |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `STRING` | `STRING` | 文本 |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
