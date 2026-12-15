# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [EasyLoader (Comfy)](#node-71) | `easy comfyLoader` | 12 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Flux)](#node-72) | `easy fluxLoader` | 10 / 5 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Full)](#node-73) | `easy fullLoader` | 17 / 6 | `PIPE_LINE` · `MODEL` · `VAE` … |
| [EasyLoader (HunyuanDiT)](#node-74) | `easy hunyuanDiTLoader` | 11 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Kolors)](#node-75) | `easy kolorsLoader` | 12 / 4 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Mochi)](#node-76) | `easy mochiLoader` | 9 / 3 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (PixArt)](#node-77) | `easy pixArtLoader` | 17 / 1 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (SV3D)](#node-78) | `easy sv3dLoader` | 8 / 1 | `PIPE_LINE` · `MODEL` · `STRING` |
| [EasyLoader (SVD)](#node-79) | `easy svdLoader` | 11 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Zero123)](#node-80) | `easy zero123Loader` | 8 / 0 | `PIPE_LINE` · `MODEL` · `VAE` |

<a name="node-71"></a>

### EasyLoader (Comfy)

Workflow ID `easy comfyLoader` · Menu `EasyUse/Loaders`

![EasyLoader (Comfy) · wiring diagram](../docs-cn/art/node-071.svg)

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
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `vae` | `VAE` | VAE |

<a name="node-72"></a>

### EasyLoader (Flux)

Workflow ID `easy fluxLoader` · Menu `EasyUse/Loaders`

![EasyLoader (Flux) · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `lora_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `empty_latent_width` | `INT` | 64 to 16384 |
| Required | `empty_latent_height` | `INT` | 64 to 16384 |
| Required | `positive` | `STRING` | Text |
| Required | `batch_size` | `INT` | 1 to 64 |
| Optional | `model_override` | `MODEL` | Diffusion model |
| Optional | `clip_override` | `CLIP` | Text encoder |
| Optional | `vae_override` | `VAE` | VAE |
| Optional | `optional_lora_stack` | `LORA_STACK` | — |
| Optional | `optional_controlnet_stack` | `CONTROL_NET_STACK` | — |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `vae` | `VAE` | VAE |

<a name="node-73"></a>

### EasyLoader (Full)

Workflow ID `easy fullLoader` · Menu `EasyUse/Loaders`

![EasyLoader (Full) · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `config_name` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `clip_skip` | `INT` | -24 to 0 |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `lora_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `empty_latent_width` | `INT` | 64 to 16384 |
| Required | `empty_latent_height` | `INT` | 64 to 16384 |
| Required | `positive` | `STRING` | Text |
| Required | `positive_token_normalization` | `COMBO` | Dropdown |
| Required | `positive_weight_interpretation` | `COMBO` | Dropdown |
| Required | `negative` | `STRING` | Text |
| Required | `negative_token_normalization` | `COMBO` | Dropdown |
| Required | `negative_weight_interpretation` | `COMBO` | Dropdown |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Optional | `model_override` | `MODEL` | Diffusion model |
| Optional | `clip_override` | `CLIP` | Text encoder |
| Optional | `vae_override` | `VAE` | VAE |
| Optional | `optional_lora_stack` | `LORA_STACK` | — |
| Optional | `optional_controlnet_stack` | `CONTROL_NET_STACK` | — |
| Optional | `a1111_prompt_style` | `BOOLEAN` | Boolean |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `vae` | `VAE` | VAE |
| Output 4 | `clip` | `CLIP` | Text encoder |
| Output 5 | `positive` | `CONDITIONING` | Conditioning |
| Output 6 | `negative` | `CONDITIONING` | Conditioning |
| Output 7 | `latent` | `LATENT` | Latent samples |

<a name="node-74"></a>

### EasyLoader (HunyuanDiT)

Workflow ID `easy hunyuanDiTLoader` · Menu `EasyUse/Loaders`

![EasyLoader (HunyuanDiT) · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `lora_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `empty_latent_width` | `INT` | 64 to 16384 |
| Required | `empty_latent_height` | `INT` | 64 to 16384 |
| Required | `positive` | `STRING` | Text |
| Required | `negative` | `STRING` | Text |
| Required | `batch_size` | `INT` | 1 to 64 |
| Optional | `optional_lora_stack` | `LORA_STACK` | — |
| Optional | `optional_controlnet_stack` | `CONTROL_NET_STACK` | — |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `vae` | `VAE` | VAE |

<a name="node-75"></a>

### EasyLoader (Kolors)

Workflow ID `easy kolorsLoader` · Menu `EasyUse/Loaders`

![EasyLoader (Kolors) · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `unet_name` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `chatglm3_name` | `COMBO` | Dropdown |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `lora_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `empty_latent_width` | `INT` | 64 to 16384 |
| Required | `empty_latent_height` | `INT` | 64 to 16384 |
| Required | `positive` | `STRING` | Text |
| Required | `negative` | `STRING` | Text |
| Required | `batch_size` | `INT` | 1 to 64 |
| Optional | `model_override` | `MODEL` | Diffusion model |
| Optional | `vae_override` | `VAE` | VAE |
| Optional | `optional_lora_stack` | `LORA_STACK` | — |
| Optional | `auto_clean_gpu` | `BOOLEAN` | Boolean |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `vae` | `VAE` | VAE |

<a name="node-76"></a>

### EasyLoader (Mochi)

Workflow ID `easy mochiLoader` · Menu `EasyUse/Loaders`

![EasyLoader (Mochi) · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `positive` | `STRING` | Text |
| Required | `negative` | `STRING` | Text |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `empty_latent_width` | `INT` | 64 to 16384 |
| Required | `empty_latent_height` | `INT` | 64 to 16384 |
| Required | `length` | `INT` | 7 to 16384 |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Optional | `model_override` | `MODEL` | Diffusion model |
| Optional | `clip_override` | `CLIP` | Text encoder |
| Optional | `vae_override` | `VAE` | VAE |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `vae` | `VAE` | VAE |

<a name="node-77"></a>

### EasyLoader (PixArt)

Workflow ID `easy pixArtLoader` · Menu `EasyUse/Loaders`

![EasyLoader (PixArt) · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `t5_type` | `COMBO` | Dropdown |
| Required | `clip_name` | `COMBO` | Dropdown |
| Required | `padding` | `INT` | 1 to 300 |
| Required | `t5_name` | `COMBO` | Dropdown |
| Required | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| Required | `dtype` | `COMBO` | Dropdown |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `lora_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `ratio` | `COMBO` | Dropdown |
| Required | `empty_latent_width` | `INT` | 64 to 16384 |
| Required | `empty_latent_height` | `INT` | 64 to 16384 |
| Required | `positive` | `STRING` | Text |
| Required | `negative` | `STRING` | Text |
| Required | `batch_size` | `INT` | 1 to 64 |
| Optional | `optional_lora_stack` | `LORA_STACK` | — |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `vae` | `VAE` | VAE |

<a name="node-78"></a>

### EasyLoader (SV3D)

Workflow ID `easy sv3dLoader` · Menu `EasyUse/Loaders`

![EasyLoader (SV3D) · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `init_image` | `IMAGE` | Image batch |
| Required | `empty_latent_width` | `INT` | 16 to 16384 |
| Required | `empty_latent_height` | `INT` | 16 to 16384 |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `interp_easing` | `COMBO` | Dropdown |
| Required | `easing_mode` | `COMBO` | Dropdown |
| Optional | `scheduler` | `STRING` | Text |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `interp_log` | `STRING` | Text |

<a name="node-79"></a>

### EasyLoader (SVD)

Workflow ID `easy svdLoader` · Menu `EasyUse/Loaders`

![EasyLoader (SVD) · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `clip_name` | `COMBO` | Dropdown |
| Required | `init_image` | `IMAGE` | Image batch |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `empty_latent_width` | `INT` | 16 to 16384 |
| Required | `empty_latent_height` | `INT` | 16 to 16384 |
| Required | `video_frames` | `INT` | 1 to 4096 |
| Required | `motion_bucket_id` | `INT` | 1 to 1023 |
| Required | `fps` | `INT` | 1 to 1024 |
| Required | `augmentation_level` | `FLOAT` | 0.0 to 10.0 |
| Optional | `optional_positive` | `STRING` | Text |
| Optional | `optional_negative` | `STRING` | Text |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `vae` | `VAE` | VAE |

<a name="node-80"></a>

### EasyLoader (Zero123)

Workflow ID `easy zero123Loader` · Menu `EasyUse/Loaders`

![EasyLoader (Zero123) · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `init_image` | `IMAGE` | Image batch |
| Required | `empty_latent_width` | `INT` | 16 to 16384 |
| Required | `empty_latent_height` | `INT` | 16 to 16384 |
| Required | `batch_size` | `INT` | 1 to 64 |
| Required | `elevation` | `FLOAT` | -180.0 to 180.0 |
| Required | `azimuth` | `FLOAT` | -180.0 to 180.0 |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `vae` | `VAE` | VAE |

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
