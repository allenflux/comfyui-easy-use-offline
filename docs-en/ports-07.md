# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Easy Apply Inpaint](#node-61) | `easy applyInpaint` | 12 / 1 | `PIPE_LINE` |
| [Easy Apply PowerPaint](#node-62) | `easy applyPowerPaint` | 12 / 0 | `PIPE_LINE` |
| [EasyCascadeLoader](#node-63) | `easy cascadeLoader` | 14 / 1 | `PIPE_LINE` · `MODEL` · `LATENT` … |
| [EasyControlnet](#node-64) | `easy controlnetLoader` | 3 / 3 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnet (Advanced)](#node-65) | `easy controlnetLoaderADV` | 3 / 5 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnet++](#node-66) | `easy controlnetLoader++` | 3 / 6 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnetStack](#node-67) | `easy controlnetStack` | 3 / 19 | `CONTROL_NET_STACK` |
| [EasyDiffusionModelLoader](#node-68) | `easy diffusionModelLoader` | 9 / 3 | `PIPE_LINE` · `MODEL` · `VAE` … |
| [EasyLLLite](#node-69) | `easy LLLiteLoader` | 7 / 0 | `MODEL` |
| [EasyLoader (A1111)](#node-70) | `easy a1111Loader` | 12 / 3 | `PIPE_LINE` · `MODEL` · `VAE` |

<a name="node-61"></a>

### Easy Apply Inpaint

Workflow ID `easy applyInpaint` · Menu `EasyUse/Inpaint`

![Easy Apply Inpaint · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `inpaint_mode` | `COMBO` | Dropdown |
| Required | `encode` | `COMBO` | Dropdown |
| Required | `grow_mask_by` | `INT` | 0 to 64 |
| Required | `dtype` | `COMBO` | `float16` / `bfloat16` / `float32` / `float64` |
| Required | `fitting` | `FLOAT` | 0.3 to 1.0 |
| Required | `function` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_at` | `INT` | 0 to 10000 |
| Required | `end_at` | `INT` | 0 to 10000 |
| Optional | `noise_mask` | `BOOLEAN` | Boolean |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-62"></a>

### Easy Apply PowerPaint

Workflow ID `easy applyPowerPaint` · Menu `EasyUse/Inpaint`

![Easy Apply PowerPaint · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `powerpaint_model` | `COMBO` | Dropdown |
| Required | `powerpaint_clip` | `COMBO` | Dropdown |
| Required | `dtype` | `COMBO` | `float16` / `bfloat16` / `float32` / `float64` |
| Required | `fitting` | `FLOAT` | 0.3 to 1.0 |
| Required | `function` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_at` | `INT` | 0 to 10000 |
| Required | `end_at` | `INT` | 0 to 10000 |
| Required | `save_memory` | `COMBO` | Dropdown |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-63"></a>

### EasyCascadeLoader

Workflow ID `easy cascadeLoader` · Menu `EasyUse/Loaders`

![EasyCascadeLoader · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `stage_c` | `COMBO` | Dropdown |
| Required | `stage_b` | `COMBO` | Dropdown |
| Required | `stage_a` | `COMBO` | Dropdown |
| Required | `clip_name` | `COMBO` | Dropdown |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `lora_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `empty_latent_width` | `INT` | 16 to 16384 |
| Required | `empty_latent_height` | `INT` | 16 to 16384 |
| Required | `compression` | `INT` | 32 to 64 |
| Required | `positive` | `STRING` | Text |
| Required | `negative` | `STRING` | Text |
| Required | `batch_size` | `INT` | 1 to 64 |
| Optional | `optional_lora_stack` | `LORA_STACK` | — |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model_c` | `MODEL` | Diffusion model |
| Output 3 | `latent_c` | `LATENT` | Latent samples |
| Output 4 | `vae` | `VAE` | VAE |

<a name="node-64"></a>

### EasyControlnet

Workflow ID `easy controlnetLoader` · Menu `EasyUse/Loaders`

![EasyControlnet · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `control_net_name` | `COMBO` | Dropdown |
| Optional | `control_net` | `CONTROL_NET` | ControlNet |
| Optional | `strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `scale_soft_weights` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |

<a name="node-65"></a>

### EasyControlnet (Advanced)

Workflow ID `easy controlnetLoaderADV` · Menu `EasyUse/Loaders`

![EasyControlnet (Advanced) · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `control_net_name` | `COMBO` | Dropdown |
| Optional | `control_net` | `CONTROL_NET` | ControlNet |
| Optional | `strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `scale_soft_weights` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |

<a name="node-66"></a>

### EasyControlnet++

Workflow ID `easy controlnetLoader++` · Menu `EasyUse/Loaders`

![EasyControlnet++ · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `control_net_name` | `COMBO` | Dropdown |
| Optional | `control_net` | `CONTROL_NET` | ControlNet |
| Optional | `strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `scale_soft_weights` | `FLOAT` | 0.0 to 1.0 |
| Optional | `union_type` | `COMBO` | Dropdown |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |

<a name="node-67"></a>

### EasyControlnetStack

Workflow ID `easy controlnetStack` · Menu `EasyUse/Loaders`

![EasyControlnetStack · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `toggle` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | `simple` / `advanced` |
| Required | `num_controlnet` | `INT` | 1 to 3 |
| Optional | `optional_controlnet_stack` | `CONTROL_NET_STACK` | — |
| Optional | `controlnet_1` | `COMBO` | Dropdown |
| Optional | `controlnet_1_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `start_percent_1` | `FLOAT` | 0.0 to 1.0 |
| Optional | `end_percent_1` | `FLOAT` | 0.0 to 1.0 |
| Optional | `scale_soft_weight_1` | `FLOAT` | 0.0 to 1.0 |
| Optional | `image_1` | `IMAGE` | Image batch |
| Optional | `controlnet_2` | `COMBO` | Dropdown |
| Optional | `controlnet_2_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `start_percent_2` | `FLOAT` | 0.0 to 1.0 |
| Optional | `end_percent_2` | `FLOAT` | 0.0 to 1.0 |
| Optional | `scale_soft_weight_2` | `FLOAT` | 0.0 to 1.0 |
| Optional | `image_2` | `IMAGE` | Image batch |
| Optional | `controlnet_3` | `COMBO` | Dropdown |
| Optional | `controlnet_3_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `start_percent_3` | `FLOAT` | 0.0 to 1.0 |
| Optional | `end_percent_3` | `FLOAT` | 0.0 to 1.0 |
| Optional | `scale_soft_weight_3` | `FLOAT` | 0.0 to 1.0 |
| Optional | `image_3` | `IMAGE` | Image batch |
| Output 1 | `controlnet_stack` | `CONTROL_NET_STACK` | — |

<a name="node-68"></a>

### EasyDiffusionModelLoader

Workflow ID `easy diffusionModelLoader` · Menu `EasyUse/Loaders`

![EasyDiffusionModelLoader · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `clip_name` | `COMBO` | Dropdown |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `empty_latent_width` | `INT` | 64 to 16384 |
| Required | `empty_latent_height` | `INT` | 64 to 16384 |
| Required | `positive` | `STRING` | Text |
| Required | `negative` | `STRING` | Text |
| Required | `batch_size` | `INT` | 1 to 64 |
| Optional | `model_override` | `MODEL` | Diffusion model |
| Optional | `clip_override` | `CLIP` | Text encoder |
| Optional | `vae_override` | `VAE` | VAE |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `vae` | `VAE` | VAE |
| Output 4 | `clip` | `CLIP` | Text encoder |
| Output 5 | `positive` | `CONDITIONING` | Conditioning |
| Output 6 | `negative` | `CONDITIONING` | Conditioning |
| Output 7 | `latent` | `LATENT` | Latent samples |

<a name="node-69"></a>

### EasyLLLite

Workflow ID `easy LLLiteLoader` · Menu `EasyUse/Loaders`

![EasyLLLite · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `cond_image` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `steps` | `INT` | 0 to 200 |
| Required | `start_percent` | `FLOAT` | 0.0 to 100.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 100.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-70"></a>

### EasyLoader (A1111)

Workflow ID `easy a1111Loader` · Menu `EasyUse/Loaders`

![EasyLoader (A1111) · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `clip_skip` | `INT` | -24 to 0 |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `lora_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `empty_latent_width` | `INT` | 64 to 16384 |
| Required | `empty_latent_height` | `INT` | 64 to 16384 |
| Required | `positive` | `STRING` | Text |
| Required | `negative` | `STRING` | Text |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Optional | `optional_lora_stack` | `LORA_STACK` | — |
| Optional | `optional_controlnet_stack` | `CONTROL_NET_STACK` | — |
| Optional | `a1111_prompt_style` | `BOOLEAN` | Boolean |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `vae` | `VAE` | VAE |

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
