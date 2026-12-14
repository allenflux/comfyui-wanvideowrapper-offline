# WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FantasyTalking Model Loader](#node-11) | `FantasyTalkingModelLoader` | 2 / 0 | `FANTASYTALKINGMODEL` |
| [FantasyTalking Wav2Vec Embeds](#node-12) | `FantasyTalkingWav2VecEmbeds` | 7 / 0 | `FANTASYTALKING_EMBEDS` |
| [HuMo Embeds](#node-13) | `HuMoEmbeds` | 7 / 5 | `WANVIDIMAGE_EMBEDS` |
| [Load Lynx Resampler](#node-14) | `LoadLynxResampler` | 2 / 0 | `LYNXRESAMPLER` |
| [Load NLF Model](#node-15) | `LoadNLFModel` | 1 / 1 | `NLFMODEL` |
| [Load VQVAE](#node-16) | `LoadVQVAE` | 1 / 0 | `VQVAE` |
| [LongCat Avatar Whisper Embeds (v1.5)](#node-17) | `LongCatAvatarWhisperEmbeds` | 8 / 4 | `MULTITALK_EMBEDS` · `AUDIO` · `INT` |
| [Lynx Encode Face IP](#node-18) | `LynxEncodeFaceIP` | 2 / 0 | `LYNXIP` |
| [Lynx InsightFace Crop](#node-19) | `LynxInsightFaceCrop` | 1 / 0 | `IMAGE` |
| [Mocha Embeds](#node-20) | `MochaEmbeds` | 5 / 2 | `WANVIDIMAGE_EMBEDS` |

<a name="node-11"></a>

### FantasyTalking Model Loader

工作流标识 `FantasyTalkingModelLoader`　·　菜单 `WanVideoWrapper`

![FantasyTalking Model Loader · 接线图](art/node-011.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `base_precision` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `FANTASYTALKINGMODEL` | — |

<a name="node-12"></a>

### FantasyTalking Wav2Vec Embeds

工作流标识 `FantasyTalkingWav2VecEmbeds`　·　菜单 `WanVideoWrapper`

![FantasyTalking Wav2Vec Embeds · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `wav2vec_model` | `WAV2VECMODEL` | — |
| 必填 | `fantasytalking_model` | `FANTASYTALKINGMODEL` | — |
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `num_frames` | `INT` | 1 ～ 1000 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 60.0 |
| 必填 | `audio_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `audio_cfg_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 输出 1 | `fantasytalking_embeds` | `FANTASYTALKING_EMBEDS` | — |

<a name="node-13"></a>

### HuMo Embeds

工作流标识 `HuMoEmbeds`　·　菜单 `WanVideoWrapper`

![HuMo Embeds · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `num_frames` | `INT` | -1 ～ 10000 |
| 必填 | `width` | `INT` | 64 ～ 4096 |
| 必填 | `height` | `INT` | 64 ～ 4096 |
| 必填 | `audio_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `audio_cfg_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `audio_start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `whisper_model` | `WHISPERMODEL` | — |
| 可选 | `vae` | `WANVAE` | — |
| 可选 | `reference_images` | `IMAGE` | 图像批次 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `tiled_vae` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-14"></a>

### Load Lynx Resampler

工作流标识 `LoadLynxResampler`　·　菜单 `WanVideoWrapper`

![Load Lynx Resampler · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | `fp32` / `bf16` / `fp16` |
| 输出 1 | `resampler` | `LYNXRESAMPLER` | — |

<a name="node-15"></a>

### Load NLF Model

工作流标识 `LoadNLFModel`　·　菜单 `WanVideoWrapper`

![Load NLF Model · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `nlf_model` | `COMBO` | 下拉选项 |
| 可选 | `warmup` | `BOOLEAN` | 布尔值 |
| 输出 1 | `nlf_model` | `NLFMODEL` | — |

<a name="node-16"></a>

### Load VQVAE

工作流标识 `LoadVQVAE`　·　菜单 `WanVideoWrapper`

![Load VQVAE · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `vqvae` | `VQVAE` | — |

<a name="node-17"></a>

### LongCat Avatar Whisper Embeds (v1.5)

工作流标识 `LongCatAvatarWhisperEmbeds`　·　菜单 `WanVideoWrapper`

![LongCat Avatar Whisper Embeds (v1.5) · 接线图](art/node-017.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `whisper_model` | `WHISPERMODEL` | — |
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
| 输出 1 | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `num_frames` | `INT` | 整数 |

<a name="node-18"></a>

### Lynx Encode Face IP

工作流标识 `LynxEncodeFaceIP`　·　菜单 `WanVideoWrapper`

![Lynx Encode Face IP · 接线图](art/node-018.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `resampler` | `LYNXRESAMPLER` | — |
| 必填 | `ip_image` | `IMAGE` | 图像批次 |
| 输出 1 | `lynx_face_embeds` | `LYNXIP` | — |

<a name="node-19"></a>

### Lynx InsightFace Crop

工作流标识 `LynxInsightFaceCrop`　·　菜单 `WanVideoWrapper`

![Lynx InsightFace Crop · 接线图](art/node-019.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `ip_image` | `IMAGE` | 图像批次 |
| 输出 2 | `ref_image` | `IMAGE` | 图像批次 |

<a name="node-20"></a>

### Mocha Embeds

工作流标识 `MochaEmbeds`　·　菜单 `WanVideoWrapper`

![Mocha Embeds · 接线图](art/node-020.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `input_video` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `ref1` | `IMAGE` | 图像批次 |
| 可选 | `ref2` | `IMAGE` | 图像批次 |
| 可选 | `tiled_vae` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
