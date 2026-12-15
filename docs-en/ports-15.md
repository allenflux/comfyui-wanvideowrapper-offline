# WanVideoWrapper · Node reference

[Node index](nodes.md) · [Previous](ports-14.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [WanVideo Empty MMAudio Latents](#node-141) | `WanVideoEmptyMMAudioLatents` | 1 / 0 | `LATENT` |
| [WanVideo Encode Ovi Audio](#node-142) | `WanVideoEncodeOviAudio` | 2 / 0 | `LATENT` |
| [WanVideo Ovi CFG](#node-143) | `WanVideoOviCFG` | 2 / 1 | `WANVIDEOTEXTEMBEDS` |

<a name="node-141"></a>

### WanVideo Empty MMAudio Latents

Workflow ID `WanVideoEmptyMMAudioLatents` · Menu `WanVideoWrapper/Ovi`

![WanVideo Empty MMAudio Latents · wiring diagram](../docs-cn/art/node-141.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `length` | `INT` | 1 to 10000 |
| Output 1 | `samples` | `LATENT` | Latent samples |

<a name="node-142"></a>

### WanVideo Encode Ovi Audio

Workflow ID `WanVideoEncodeOviAudio` · Menu `WanVideoWrapper/Ovi`

![WanVideo Encode Ovi Audio · wiring diagram](../docs-cn/art/node-142.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mmaudio_vae` | `MMAUDIOVAE` | — |
| Required | `audio` | `AUDIO` | Audio |
| Output 1 | `samples` | `LATENT` | Latent samples |

<a name="node-143"></a>

### WanVideo Ovi CFG

Workflow ID `WanVideoOviCFG` · Menu `WanVideoWrapper/Ovi`

![WanVideo Ovi CFG · wiring diagram](../docs-cn/art/node-143.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| Required | `ovi_audio_cfg` | `FLOAT` | 0.0 to 100.0 |
| Optional | `ovi_negative_text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| Output 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |

[Node index](nodes.md) · [Previous](ports-14.md)
