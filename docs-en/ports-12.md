# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [WanVideo Set Radial Attention](#node-111) | `WanVideoSetRadialAttention` | 7 / 0 | `WANVIDEOMODEL` |
| [WanVideo Sigma To Step](#node-112) | `WanVideoSigmaToStep` | 1 / 0 | `INT` |
| [WanVideo SLG](#node-113) | `WanVideoSLG` | 3 / 0 | `SLGARGS` |
| [WanVideo SVIPro Embeds](#node-114) | `WanVideoSVIProEmbeds` | 2 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo T5 Text Encoder Loader](#node-115) | `LoadWanVideoT5TextEncoder` | 2 / 2 | `WANTEXTENCODER` |
| [WanVideo TeaCache](#node-116) | `WanVideoTeaCache` | 5 / 1 | `CACHEARGS` |
| [WanVideo TextEmbed Bridge](#node-117) | `WanVideoTextEmbedBridge` | 1 / 1 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo TextEncode](#node-118) | `WanVideoTextEncode` | 2 / 5 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo TextEncode Cached](#node-119) | `WanVideoTextEncodeCached` | 7 / 1 | `WANVIDEOTEXTEMBEDS` · `STRING` |
| [WanVideo TextEncodeSingle](#node-120) | `WanVideoTextEncodeSingle` | 1 / 5 | `WANVIDEOTEXTEMBEDS` |

<a name="node-111"></a>

### WanVideo Set Radial Attention

Workflow ID `WanVideoSetRadialAttention` · Menu `WanVideoWrapper`

![WanVideo Set Radial Attention · wiring diagram](../docs-cn/art/node-111.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `WANVIDEOMODEL` | — |
| Required | `dense_attention_mode` | `COMBO` | Dropdown |
| Required | `dense_blocks` | `INT` | 0 to 40 |
| Required | `dense_vace_blocks` | `INT` | 0 to 15 |
| Required | `dense_timesteps` | `INT` | 0 to 100 |
| Required | `decay_factor` | `FLOAT` | 0 to 1 |
| Required | `block_size` | `COMBO` | Dropdown |
| Output 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-112"></a>

### WanVideo Sigma To Step

Workflow ID `WanVideoSigmaToStep` · Menu `WanVideoWrapper`

![WanVideo Sigma To Step · wiring diagram](../docs-cn/art/node-112.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigma` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `step` | `INT` | Integer |

<a name="node-113"></a>

### WanVideo SLG

Workflow ID `WanVideoSLG` · Menu `WanVideoWrapper`

![WanVideo SLG · wiring diagram](../docs-cn/art/node-113.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `blocks` | `STRING` | Text |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `slg_args` | `SLGARGS` | — |

<a name="node-114"></a>

### WanVideo SVIPro Embeds

Workflow ID `WanVideoSVIProEmbeds` · Menu `WanVideoWrapper`

![WanVideo SVIPro Embeds · wiring diagram](../docs-cn/art/node-114.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anchor_samples` | `LATENT` | Latent samples |
| Required | `num_frames` | `INT` | 1 to 10000 |
| Optional | `prev_samples` | `LATENT` | Latent samples |
| Optional | `motion_latent_count` | `INT` | 0 to 100 |
| Output 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-115"></a>

### WanVideo T5 Text Encoder Loader

Workflow ID `LoadWanVideoT5TextEncoder` · Menu `WanVideoWrapper`

![WanVideo T5 Text Encoder Loader · wiring diagram](../docs-cn/art/node-115.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | `fp32` / `bf16` |
| Optional | `load_device` | `COMBO` | Dropdown |
| Optional | `quantization` | `COMBO` | Dropdown |
| Output 1 | `wan_t5_model` | `WANTEXTENCODER` | — |

<a name="node-116"></a>

### WanVideo TeaCache

Workflow ID `WanVideoTeaCache` · Menu `WanVideoWrapper`

![WanVideo TeaCache · wiring diagram](../docs-cn/art/node-116.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `rel_l1_thresh` | `FLOAT` | 0.0 to 1.0 |
| Required | `start_step` | `INT` | 0 to 9999 |
| Required | `end_step` | `INT` | -1 to 9999 |
| Required | `cache_device` | `COMBO` | Dropdown |
| Required | `use_coefficients` | `BOOLEAN` | Boolean |
| Optional | `mode` | `COMBO` | `e` / `e0` |
| Output 1 | `cache_args` | `CACHEARGS` | — |

<a name="node-117"></a>

### WanVideo TextEmbed Bridge

Workflow ID `WanVideoTextEmbedBridge` · Menu `WanVideoWrapper`

![WanVideo TextEmbed Bridge · wiring diagram](../docs-cn/art/node-117.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |

<a name="node-118"></a>

### WanVideo TextEncode

Workflow ID `WanVideoTextEncode` · Menu `WanVideoWrapper`

![WanVideo TextEncode · wiring diagram](../docs-cn/art/node-118.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive_prompt` | `STRING` | Text |
| Required | `negative_prompt` | `STRING` | Text |
| Optional | `t5` | `WANTEXTENCODER` | — |
| Optional | `force_offload` | `BOOLEAN` | Boolean |
| Optional | `model_to_offload` | `WANVIDEOMODEL` | — |
| Optional | `use_disk_cache` | `BOOLEAN` | Boolean |
| Optional | `device` | `COMBO` | `gpu` / `cpu` |
| Output 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |

<a name="node-119"></a>

### WanVideo TextEncode Cached

Workflow ID `WanVideoTextEncodeCached` · Menu `WanVideoWrapper`

![WanVideo TextEncode Cached · wiring diagram](../docs-cn/art/node-119.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | `fp32` / `bf16` |
| Required | `positive_prompt` | `STRING` | Text |
| Required | `negative_prompt` | `STRING` | Text |
| Required | `quantization` | `COMBO` | Dropdown |
| Required | `use_disk_cache` | `BOOLEAN` | Boolean |
| Required | `device` | `COMBO` | `gpu` / `cpu` |
| Optional | `extender_args` | `WANVIDEOPROMPTEXTENDER_ARGS` | — |
| Output 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| Output 2 | `negative_text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| Output 3 | `positive_prompt` | `STRING` | Text |

<a name="node-120"></a>

### WanVideo TextEncodeSingle

Workflow ID `WanVideoTextEncodeSingle` · Menu `WanVideoWrapper`

![WanVideo TextEncodeSingle · wiring diagram](../docs-cn/art/node-120.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Optional | `t5` | `WANTEXTENCODER` | — |
| Optional | `force_offload` | `BOOLEAN` | Boolean |
| Optional | `model_to_offload` | `WANVIDEOMODEL` | — |
| Optional | `use_disk_cache` | `BOOLEAN` | Boolean |
| Optional | `device` | `COMBO` | `gpu` / `cpu` |
| Output 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)
