# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy wildcardsMatrix](#node-161) | `easy wildcardsMatrix` | 4 / 1 | `STRING` · `INT` |
| [EasyCascadeKsampler](#node-162) | `easy cascadeKSampler` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyCascadeKsampler (Full)](#node-163) | `easy fullCascadeKSampler` | 12 / 3 | `PIPE_LINE` · `MODEL` · `LATENT` |
| [EasyKSampler](#node-164) | `easy kSampler` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyKSampler (Custom)](#node-165) | `easy kSamplerCustom` | 4 / 1 | `PIPE_LINE` · `LATENT` · `IMAGE` |
| [EasyKsampler (Downscale Unet)](#node-166) | `easy kSamplerDownscaleUnet` | 12 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyKSampler (Full)](#node-167) | `easy fullkSampler` | 9 / 9 | `PIPE_LINE` · `IMAGE` · `MODEL` … |
| [EasyKSampler (Inpainting)](#node-168) | `easy kSamplerInpainting` | 6 / 2 | `PIPE_LINE` · `IMAGE` · `VAE` |
| [EasyKSampler (LayerDiffuse)](#node-169) | `easy kSamplerLayerDiffusion` | 4 / 1 | `PIPE_LINE` · `IMAGE` · `MASK` |
| [EasyKSampler (SDTurbo)](#node-170) | `easy kSamplerSDTurbo` | 4 / 1 | `PIPE_LINE` · `IMAGE` |

<a name="node-161"></a>

### easy wildcardsMatrix

Workflow ID `easy wildcardsMatrix` · Menu `EasyUse/Prompt`

![easy wildcardsMatrix · wiring diagram](../docs-cn/art/node-161.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `Select to add LoRA` | `COMBO` | Dropdown |
| Required | `Select to add Wildcard` | `COMBO` | Dropdown |
| Required | `offset` | `INT` | Integer |
| Optional | `output_limit` | `INT` | Integer |
| Output 1 | `populated_text` | `STRING` | List |
| Output 2 | `total` | `INT` | Integer |
| Output 3 | `factors` | `INT` | List |

<a name="node-162"></a>

### EasyCascadeKsampler

Workflow ID `easy cascadeKSampler` · Menu `EasyUse/Sampler`

![EasyCascadeKsampler · wiring diagram](../docs-cn/art/node-162.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `model_c` | `MODEL` | Diffusion model |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-163"></a>

### EasyCascadeKsampler (Full)

Workflow ID `easy fullCascadeKSampler` · Menu `EasyUse/Sampler`

![EasyCascadeKsampler (Full) · wiring diagram](../docs-cn/art/node-163.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `encode_vae_name` | `COMBO` | Dropdown |
| Required | `decode_vae_name` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Optional | `image_to_latent_c` | `IMAGE` | Image batch |
| Optional | `latent_c` | `LATENT` | Latent samples |
| Optional | `model_c` | `MODEL` | Diffusion model |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model_b` | `MODEL` | Diffusion model |
| Output 3 | `latent_b` | `LATENT` | Latent samples |

This node can serve as a workflow output.

<a name="node-164"></a>

### EasyKSampler

Workflow ID `easy kSampler` · Menu `EasyUse/Sampler`

![EasyKSampler · wiring diagram](../docs-cn/art/node-164.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-165"></a>

### EasyKSampler (Custom)

Workflow ID `easy kSamplerCustom` · Menu `EasyUse/Sampler`

![EasyKSampler (Custom) · wiring diagram](../docs-cn/art/node-165.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `output` | `LATENT` | Latent samples |
| Output 3 | `denoised_output` | `LATENT` | Latent samples |
| Output 4 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-166"></a>

### EasyKsampler (Downscale Unet)

Workflow ID `easy kSamplerDownscaleUnet` · Menu `EasyUse/Sampler`

![EasyKsampler (Downscale Unet) · wiring diagram](../docs-cn/art/node-166.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `downscale_mode` | `COMBO` | Dropdown |
| Required | `block_number` | `INT` | 1 to 32 |
| Required | `downscale_factor` | `FLOAT` | 0.1 to 9.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `downscale_after_skip` | `BOOLEAN` | Boolean |
| Required | `downscale_method` | `COMBO` | Dropdown |
| Required | `upscale_method` | `COMBO` | `bicubic` / `nearest-exact` / `bilinear` / `area` / `bislerp` |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-167"></a>

### EasyKSampler (Full)

Workflow ID `easy fullkSampler` · Menu `EasyUse/Sampler`

![EasyKSampler (Full) · wiring diagram](../docs-cn/art/node-167.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `seed` | `INT` | Integer |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `latent` | `LATENT` | Latent samples |
| Optional | `vae` | `VAE` | VAE |
| Optional | `clip` | `CLIP` | Text encoder |
| Optional | `xyPlot` | `XYPLOT` | — |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `image` | `IMAGE` | Image batch |
| Output 3 | `model` | `MODEL` | Diffusion model |
| Output 4 | `positive` | `CONDITIONING` | Conditioning |
| Output 5 | `negative` | `CONDITIONING` | Conditioning |
| Output 6 | `latent` | `LATENT` | Latent samples |
| Output 7 | `vae` | `VAE` | VAE |
| Output 8 | `clip` | `CLIP` | Text encoder |
| Output 9 | `seed` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-168"></a>

### EasyKSampler (Inpainting)

Workflow ID `easy kSamplerInpainting` · Menu `EasyUse/Sampler`

![EasyKSampler (Inpainting) · wiring diagram](../docs-cn/art/node-168.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `grow_mask_by` | `INT` | 0 to 64 |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Required | `additional` | `COMBO` | Dropdown |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `image` | `IMAGE` | Image batch |
| Output 3 | `vae` | `VAE` | VAE |

This node can serve as a workflow output.

<a name="node-169"></a>

### EasyKSampler (LayerDiffuse)

Workflow ID `easy kSamplerLayerDiffusion` · Menu `EasyUse/Sampler`

![EasyKSampler (LayerDiffuse) · wiring diagram](../docs-cn/art/node-169.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `final_image` | `IMAGE` | Image batch |
| Output 3 | `original_image` | `IMAGE` | Image batch |
| Output 4 | `alpha` | `MASK` | List |

This node can serve as a workflow output.

<a name="node-170"></a>

### EasyKSampler (SDTurbo)

Workflow ID `easy kSamplerSDTurbo` · Menu `EasyUse/Sampler`

![EasyKSampler (SDTurbo) · wiring diagram](../docs-cn/art/node-170.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)
