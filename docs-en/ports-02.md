# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `FantasyTalkingModelLoader` · Menu `WanVideoWrapper`

![FantasyTalking Model Loader · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `base_precision` | `COMBO` | Dropdown |
| Output 1 | `model` | `FANTASYTALKINGMODEL` | — |

<a name="node-12"></a>

### FantasyTalking Wav2Vec Embeds

Workflow ID `FantasyTalkingWav2VecEmbeds` · Menu `WanVideoWrapper`

![FantasyTalking Wav2Vec Embeds · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `wav2vec_model` | `WAV2VECMODEL` | — |
| Required | `fantasytalking_model` | `FANTASYTALKINGMODEL` | — |
| Required | `audio` | `AUDIO` | Audio |
| Required | `num_frames` | `INT` | 1 to 1000 |
| Required | `fps` | `FLOAT` | 1.0 to 60.0 |
| Required | `audio_scale` | `FLOAT` | 0.0 to 100.0 |
| Required | `audio_cfg_scale` | `FLOAT` | 0.0 to 100.0 |
| Output 1 | `fantasytalking_embeds` | `FANTASYTALKING_EMBEDS` | — |

<a name="node-13"></a>

### HuMo Embeds

Workflow ID `HuMoEmbeds` · Menu `WanVideoWrapper`

![HuMo Embeds · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `num_frames` | `INT` | -1 to 10000 |
| Required | `width` | `INT` | 64 to 4096 |
| Required | `height` | `INT` | 64 to 4096 |
| Required | `audio_scale` | `FLOAT` | 0.0 to 100.0 |
| Required | `audio_cfg_scale` | `FLOAT` | 0.0 to 100.0 |
| Required | `audio_start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `whisper_model` | `WHISPERMODEL` | — |
| Optional | `vae` | `WANVAE` | — |
| Optional | `reference_images` | `IMAGE` | Image batch |
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `tiled_vae` | `BOOLEAN` | Boolean |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-14"></a>

### Load Lynx Resampler

Workflow ID `LoadLynxResampler` · Menu `WanVideoWrapper`

![Load Lynx Resampler · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | `fp32` / `bf16` / `fp16` |
| Output 1 | `resampler` | `LYNXRESAMPLER` | — |

<a name="node-15"></a>

### Load NLF Model

Workflow ID `LoadNLFModel` · Menu `WanVideoWrapper`

![Load NLF Model · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `nlf_model` | `COMBO` | Dropdown |
| Optional | `warmup` | `BOOLEAN` | Boolean |
| Output 1 | `nlf_model` | `NLFMODEL` | — |

<a name="node-16"></a>

### Load VQVAE

Workflow ID `LoadVQVAE` · Menu `WanVideoWrapper`

![Load VQVAE · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Output 1 | `vqvae` | `VQVAE` | — |

<a name="node-17"></a>

### LongCat Avatar Whisper Embeds (v1.5)

Workflow ID `LongCatAvatarWhisperEmbeds` · Menu `WanVideoWrapper`

![LongCat Avatar Whisper Embeds (v1.5) · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `whisper_model` | `WHISPERMODEL` | — |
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
| Output 1 | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `num_frames` | `INT` | Integer |

<a name="node-18"></a>

### Lynx Encode Face IP

Workflow ID `LynxEncodeFaceIP` · Menu `WanVideoWrapper`

![Lynx Encode Face IP · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `resampler` | `LYNXRESAMPLER` | — |
| Required | `ip_image` | `IMAGE` | Image batch |
| Output 1 | `lynx_face_embeds` | `LYNXIP` | — |

<a name="node-19"></a>

### Lynx InsightFace Crop

Workflow ID `LynxInsightFaceCrop` · Menu `WanVideoWrapper`

![Lynx InsightFace Crop · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `ip_image` | `IMAGE` | Image batch |
| Output 2 | `ref_image` | `IMAGE` | Image batch |

<a name="node-20"></a>

### Mocha Embeds

Workflow ID `MochaEmbeds` · Menu `WanVideoWrapper`

![Mocha Embeds · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `WANVAE` | — |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Required | `input_video` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `ref1` | `IMAGE` | Image batch |
| Optional | `ref2` | `IMAGE` | Image batch |
| Optional | `tiled_vae` | `BOOLEAN` | Boolean |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
