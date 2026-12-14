# ComfyUI-WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo Empty MMAudio Latents](#node-141) | `WanVideoEmptyMMAudioLatents` | 1 / 0 | `LATENT` |
| [WanVideo Encode Ovi Audio](#node-142) | `WanVideoEncodeOviAudio` | 2 / 0 | `LATENT` |
| [WanVideo Ovi CFG](#node-143) | `WanVideoOviCFG` | 2 / 1 | `WANVIDEOTEXTEMBEDS` |

<a name="node-141"></a>

### WanVideo Empty MMAudio Latents

工作流标识 `WanVideoEmptyMMAudioLatents`　·　菜单 `WanVideoWrapper/Ovi`

```mermaid
flowchart LR
    N["WanVideo Empty MMAudio Latents"]
    A["length · INT"] -->|必填| N
    N -->|输出| Z["samples · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `length` | `INT` | 1 ～ 10000 |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |

<a name="node-142"></a>

### WanVideo Encode Ovi Audio

工作流标识 `WanVideoEncodeOviAudio`　·　菜单 `WanVideoWrapper/Ovi`

```mermaid
flowchart LR
    N["WanVideo Encode Ovi Audio"]
    A["mmaudio_vae · MMAUDIOVAE<br/>audio · AUDIO"] -->|必填| N
    N -->|输出| Z["samples · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mmaudio_vae` | `MMAUDIOVAE` | — |
| 必填 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |

<a name="node-143"></a>

### WanVideo Ovi CFG

工作流标识 `WanVideoOviCFG`　·　菜单 `WanVideoWrapper/Ovi`

```mermaid
flowchart LR
    N["WanVideo Ovi CFG"]
    A["original_text_embeds · WANVIDEOTEXTEMBEDS<br/>ovi_audio_cfg · FLOAT"] -->|必填| N
    B["ovi_negative_text_embeds · WANVIDEOTEXTEMBEDS"] -->|可选| N
    N -->|输出| Z["text_embeds · WANVIDEOTEXTEMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| 必填 | `ovi_audio_cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 可选 | `ovi_negative_text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| 输出 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-14.md)
