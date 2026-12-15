# WanVideoWrapper

[简体中文](readme.md) · English

## About

Build Wan video workflows for clip continuation and character animation. Combine reference frames, pose, facial features, and audio with model loading and sampling.

**Features**

- Video continuation with a configurable frame count
- Independent latent strengths for the first and last frames
- Tiled decoding of video frames

<details>
<summary>Supported options for common parameters</summary>

- [WanVideo Decode](docs-en/ports-07.md#node-66) · `normalization`  
  `default` · `minmax` · `none`

</details>

<a name="catalog"></a>

[Browse all 143 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Continue a clip from its final frames</summary>

1. Load the preceding clip.
2. Extract its final frames.
3. Encode the continuation conditions.
4. Sample and decode the next clip.

Nodes · [Extract Start Frames For Continuations](docs-en/ports-01.md#node-10) · [WanVideo ImageToVideo Encode](docs-en/ports-09.md#node-81) · [WanVideo Sampler](docs-en/ports-11.md#node-102) · [WanVideo Decode](docs-en/ports-07.md#node-66)

![Continue a clip from its final frames (Chinese diagram)](docs-cn/art/workflow.svg)

![Extract Start Frames For Continuations wiring diagram](docs-cn/art/node-010.svg)

</details>

<details>
<summary>Build a linear schedule</summary>

Interpolate from `1.0` to `3.0` over `3` steps using `linear` interpolation.

Example node · [Create Schedule Float List](docs-en/ports-01.md#node-6)

![Build a linear schedule](docs-cn/art/node-006.svg)

</details>

## ComfyUI workflow

[Build a linear schedule · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/113-float-schedule.json)

The preview should contain `2.0`.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-wanvideowrapper-offline@1.4.13 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Extract Start Frames For Continuations`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](readme.md#original)
