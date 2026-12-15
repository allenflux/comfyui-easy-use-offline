# Easy Use

[简体中文](README.md) · English

## About

Build sampling workflows and compare settings such as step count, CFG scale and LoRA strength in an XY grid.

**Features**

- Compare sampling steps, CFG, checkpoints and LoRAs
- Swap axes and customize grid spacing
- Keep individual images alongside the comparison grid

<a name="catalog"></a>

[Browse all 210 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Compare sampling steps and CFG scale</summary>

1. Fix the prompt and seed.
2. Plot sampling steps horizontally.
3. Plot CFG scale vertically.
4. Compare images in the grid.

Nodes · [XY Plot](docs-en/ports-14.md#node-137)

![Compare sampling steps and CFG scale (Chinese diagram)](docs-cn/art/workflow.svg)

![XY Plot wiring diagram](docs-cn/art/node-137.svg)

</details>

<details>
<summary>Integer addition</summary>

The `add` operation sums the integers `17` and `24`.

Example node · [easy mathInt](docs-en/ports-12.md#node-117)

![Integer addition](docs-cn/art/node-117.svg)

</details>

## ComfyUI workflow

[Integer addition · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/021-easy-integer-add.json)

The preview should contain `41`.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-easy-use-offline@1.4.8 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `XY Plot`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
