# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [WanVideo RoPE Function](#node-101) | `WanVideoRoPEFunction` | 4 / 0 | `COMBO` |
| [WanVideo Sampler](#node-102) | `WanVideoSampler` | 9 / 21 | `LATENT` |
| [WanVideo Sampler From Settings](#node-103) | `WanVideoSamplerFromSettings` | 1 / 0 | `LATENT` |
| [WanVideo Sampler Settings](#node-104) | `WanVideoSamplerSettings` | 9 / 21 | `SAMPLER_ARGS` |
| [WanVideo Sampler v2](#node-105) | `WanVideoSamplerv2` | 6 / 4 | `LATENT` |
| [WanVideo Scheduler](#node-106) | `WanVideoScheduler` | 5 / 2 | `SIGMAS` · `INT` · `FLOAT` … |
| [WanVideo Scheduler v2](#node-107) | `WanVideoSchedulerv2` | 5 / 2 | `WANVIDEOSCHEDULER` |
| [WanVideo Set Attention Mode Override](#node-108) | `WanVideoSetAttentionModeOverride` | 5 / 1 | `WANVIDEOMODEL` |
| [WanVideo Set BlockSwap](#node-109) | `WanVideoSetBlockSwap` | 1 / 1 | `WANVIDEOMODEL` |
| [WanVideo Set LoRAs](#node-110) | `WanVideoSetLoRAs` | 1 / 1 | `WANVIDEOMODEL` |

<a name="node-101"></a>

### WanVideo RoPE Function

Workflow ID `WanVideoRoPEFunction` · Menu `WanVideoWrapper`

![WanVideo RoPE Function · wiring diagram](../docs-cn/art/node-101.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `rope_function` | `COMBO` | Dropdown |
| Required | `ntk_scale_f` | `FLOAT` | 0.0 to 100.0 |
| Required | `ntk_scale_h` | `FLOAT` | 0.0 to 100.0 |
| Required | `ntk_scale_w` | `FLOAT` | 0.0 to 100.0 |
| Output 1 | `rope_function` | `COMBO` | Dropdown |

<a name="node-102"></a>

### WanVideo Sampler

Workflow ID `WanVideoSampler` · Menu `WanVideoWrapper`

![WanVideo Sampler · wiring diagram](../docs-cn/art/node-102.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `WANVIDEOMODEL` | — |
| Required | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `steps` | `INT` | Integer |
| Required | `cfg` | `FLOAT` | 0.0 to 30.0 |
| Required | `shift` | `FLOAT` | 0.0 to 1000.0 |
| Required | `seed` | `INT` | Integer |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `riflex_freq_index` | `INT` | 0 to 1000 |
| Optional | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| Optional | `samples` | `LATENT` | Latent samples |
| Optional | `denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `feta_args` | `FETAARGS` | — |
| Optional | `context_options` | `WANVIDCONTEXT` | — |
| Optional | `cache_args` | `CACHEARGS` | — |
| Optional | `flowedit_args` | `FLOWEDITARGS` | — |
| Optional | `batched_cfg` | `BOOLEAN` | Boolean |
| Optional | `slg_args` | `SLGARGS` | — |
| Optional | `rope_function` | `COMBO` | Dropdown |
| Optional | `loop_args` | `LOOPARGS` | — |
| Optional | `experimental_args` | `EXPERIMENTALARGS` | — |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `unianimate_poses` | `UNIANIMATE_POSE` | — |
| Optional | `fantasytalking_embeds` | `FANTASYTALKING_EMBEDS` | — |
| Optional | `uni3c_embeds` | `UNI3C_EMBEDS` | — |
| Optional | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |
| Optional | `freeinit_args` | `FREEINITARGS` | — |
| Optional | `start_step` | `INT` | 0 to 10000 |
| Optional | `end_step` | `INT` | -1 to 10000 |
| Optional | `add_noise_to_samples` | `BOOLEAN` | Boolean |
| Output 1 | `samples` | `LATENT` | Latent samples |
| Output 2 | `denoised_samples` | `LATENT` | Latent samples |

<a name="node-103"></a>

### WanVideo Sampler From Settings

Workflow ID `WanVideoSamplerFromSettings` · Menu `WanVideoWrapper`

![WanVideo Sampler From Settings · wiring diagram](../docs-cn/art/node-103.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sampler_inputs` | `SAMPLER_ARGS` | — |
| Output 1 | `samples` | `LATENT` | Latent samples |
| Output 2 | `denoised_samples` | `LATENT` | Latent samples |

<a name="node-104"></a>

### WanVideo Sampler Settings

Workflow ID `WanVideoSamplerSettings` · Menu `WanVideoWrapper`

![WanVideo Sampler Settings · wiring diagram](../docs-cn/art/node-104.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `WANVIDEOMODEL` | — |
| Required | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `steps` | `INT` | Integer |
| Required | `cfg` | `FLOAT` | 0.0 to 30.0 |
| Required | `shift` | `FLOAT` | 0.0 to 1000.0 |
| Required | `seed` | `INT` | Integer |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `riflex_freq_index` | `INT` | 0 to 1000 |
| Optional | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| Optional | `samples` | `LATENT` | Latent samples |
| Optional | `denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `feta_args` | `FETAARGS` | — |
| Optional | `context_options` | `WANVIDCONTEXT` | — |
| Optional | `cache_args` | `CACHEARGS` | — |
| Optional | `flowedit_args` | `FLOWEDITARGS` | — |
| Optional | `batched_cfg` | `BOOLEAN` | Boolean |
| Optional | `slg_args` | `SLGARGS` | — |
| Optional | `rope_function` | `COMBO` | Dropdown |
| Optional | `loop_args` | `LOOPARGS` | — |
| Optional | `experimental_args` | `EXPERIMENTALARGS` | — |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `unianimate_poses` | `UNIANIMATE_POSE` | — |
| Optional | `fantasytalking_embeds` | `FANTASYTALKING_EMBEDS` | — |
| Optional | `uni3c_embeds` | `UNI3C_EMBEDS` | — |
| Optional | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |
| Optional | `freeinit_args` | `FREEINITARGS` | — |
| Optional | `start_step` | `INT` | 0 to 10000 |
| Optional | `end_step` | `INT` | -1 to 10000 |
| Optional | `add_noise_to_samples` | `BOOLEAN` | Boolean |
| Output 1 | `sampler_inputs` | `SAMPLER_ARGS` | — |

<a name="node-105"></a>

### WanVideo Sampler v2

Workflow ID `WanVideoSamplerv2` · Menu `WanVideoWrapper`

![WanVideo Sampler v2 · wiring diagram](../docs-cn/art/node-105.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `WANVIDEOMODEL` | — |
| Required | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| Required | `cfg` | `FLOAT` | 0.0 to 30.0 |
| Required | `seed` | `INT` | Integer |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Required | `scheduler` | `WANVIDEOSCHEDULER` | — |
| Optional | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| Optional | `samples` | `LATENT` | Latent samples |
| Optional | `add_noise_to_samples` | `BOOLEAN` | Boolean |
| Optional | `extra_args` | `WANVIDSAMPLEREXTRAARGS` | — |
| Output 1 | `samples` | `LATENT` | Latent samples |
| Output 2 | `denoised_samples` | `LATENT` | Latent samples |

<a name="node-106"></a>

### WanVideo Scheduler

Workflow ID `WanVideoScheduler` · Menu `WanVideoWrapper`

![WanVideo Scheduler · wiring diagram](../docs-cn/art/node-106.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | Integer |
| Required | `shift` | `FLOAT` | 0.0 to 1000.0 |
| Required | `start_step` | `INT` | Integer |
| Required | `end_step` | `INT` | Integer |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `enhance_hf` | `BOOLEAN` | Boolean |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 2 | `steps` | `INT` | Integer |
| Output 3 | `shift` | `FLOAT` | Float |
| Output 4 | `scheduler` | `COMBO` | Dropdown |
| Output 5 | `start_step` | `INT` | Integer |
| Output 6 | `end_step` | `INT` | Integer |

<a name="node-107"></a>

### WanVideo Scheduler v2

Workflow ID `WanVideoSchedulerv2` · Menu `WanVideoWrapper`

![WanVideo Scheduler v2 · wiring diagram](../docs-cn/art/node-107.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | Integer |
| Required | `shift` | `FLOAT` | 0.0 to 1000.0 |
| Required | `start_step` | `INT` | Integer |
| Required | `end_step` | `INT` | Integer |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `enhance_hf` | `BOOLEAN` | Boolean |
| Output 1 | `scheduler` | `WANVIDEOSCHEDULER` | — |

<a name="node-108"></a>

### WanVideo Set Attention Mode Override

Workflow ID `WanVideoSetAttentionModeOverride` · Menu `WanVideoWrapper`

![WanVideo Set Attention Mode Override · wiring diagram](../docs-cn/art/node-108.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `WANVIDEOMODEL` | — |
| Required | `attention_mode` | `COMBO` | Dropdown |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | 1 to 10000 |
| Required | `verbose` | `BOOLEAN` | Boolean |
| Optional | `blocks` | `INT` | Connected input |
| Output 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-109"></a>

### WanVideo Set BlockSwap

Workflow ID `WanVideoSetBlockSwap` · Menu `WanVideoWrapper`

![WanVideo Set BlockSwap · wiring diagram](../docs-cn/art/node-109.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `WANVIDEOMODEL` | — |
| Optional | `block_swap_args` | `BLOCKSWAPARGS` | — |
| Output 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-110"></a>

### WanVideo Set LoRAs

Workflow ID `WanVideoSetLoRAs` · Menu `WanVideoWrapper`

![WanVideo Set LoRAs · wiring diagram](../docs-cn/art/node-110.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `WANVIDEOMODEL` | — |
| Optional | `lora` | `WANVIDLORA` | — |
| Output 1 | `model` | `WANVIDEOMODEL` | — |

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)
