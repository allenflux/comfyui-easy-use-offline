# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [PreSampling (Advanced)](#node-141) | `easy preSamplingAdvanced` | 10 / 2 | `PIPE_LINE` |
| [PreSampling (Cascade)](#node-142) | `easy preSamplingCascade` | 9 / 2 | `PIPE_LINE` |
| [PreSampling (Custom)](#node-143) | `easy preSamplingCustom` | 18 / 4 | `PIPE_LINE` |
| [PreSampling (DynamicCFG)](#node-144) | `easy preSamplingDynamicCFG` | 9 / 2 | `PIPE_LINE` |
| [PreSampling (LayerDiffuse ADDTL)](#node-145) | `easy preSamplingLayerDiffusionADDTL` | 4 / 3 | `PIPE_LINE` |
| [PreSampling (LayerDiffuse)](#node-146) | `easy preSamplingLayerDiffusion` | 9 / 3 | `PIPE_LINE` |
| [PreSampling (NoiseIn)](#node-147) | `easy preSamplingNoiseIn` | 8 / 2 | `PIPE_LINE` |
| [PreSampling (SDTurbo)](#node-148) | `easy preSamplingSdTurbo` | 14 / 0 | `PIPE_LINE` |
| [easy multiAngle](#node-149) | `easy multiAngle` | 0 / 1 | `STRING` · `EASY_MULTI_ANGLE` |
| [easy negative](#node-150) | `easy negative` | 1 / 0 | `STRING` |

<a name="node-141"></a>

### PreSampling (Advanced)

Workflow ID `easy preSamplingAdvanced` · Menu `EasyUse/PreSampling`

![PreSampling (Advanced) · wiring diagram](../docs-cn/art/node-141.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `start_at_step` | `INT` | 0 to 10000 |
| Required | `end_at_step` | `INT` | 0 to 10000 |
| Required | `add_noise` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `return_with_leftover_noise` | `COMBO` | Dropdown |
| Optional | `image_to_latent` | `IMAGE` | Image batch |
| Optional | `latent` | `LATENT` | Latent samples |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-142"></a>

### PreSampling (Cascade)

Workflow ID `easy preSamplingCascade` · Menu `EasyUse/PreSampling`

![PreSampling (Cascade) · wiring diagram](../docs-cn/art/node-142.svg)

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
| Required | `seed` | `INT` | Integer |
| Optional | `image_to_latent_c` | `IMAGE` | Image batch |
| Optional | `latent_c` | `LATENT` | Latent samples |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-143"></a>

### PreSampling (Custom)

Workflow ID `easy preSamplingCustom` · Menu `EasyUse/PreSampling`

![PreSampling (Custom) · wiring diagram](../docs-cn/art/node-143.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `guider` | `COMBO` | Dropdown |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `cfg_negative` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `coeff` | `FLOAT` | 0.8 to 1.5 |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `sigma_max` | `FLOAT` | 0.0 to 1000.0 |
| Required | `sigma_min` | `FLOAT` | 0.0 to 1000.0 |
| Required | `rho` | `FLOAT` | 0.0 to 100.0 |
| Required | `beta_d` | `FLOAT` | 0.0 to 1000.0 |
| Required | `beta_min` | `FLOAT` | 0.0 to 1000.0 |
| Required | `eps_s` | `FLOAT` | 0.0 to 1.0 |
| Required | `flip_sigmas` | `BOOLEAN` | Boolean |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `add_noise` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Optional | `image_to_latent` | `IMAGE` | Image batch |
| Optional | `latent` | `LATENT` | Latent samples |
| Optional | `optional_sampler` | `SAMPLER` | Sampler |
| Optional | `optional_sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-144"></a>

### PreSampling (DynamicCFG)

Workflow ID `easy preSamplingDynamicCFG` · Menu `EasyUse/PreSampling`

![PreSampling (DynamicCFG) · wiring diagram](../docs-cn/art/node-144.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `cfg_mode` | `COMBO` | Dropdown |
| Required | `cfg_scale_min` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `seed` | `INT` | Integer |
| Optional | `image_to_latent` | `IMAGE` | Image batch |
| Optional | `latent` | `LATENT` | Latent samples |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-145"></a>

### PreSampling (LayerDiffuse ADDTL)

Workflow ID `easy preSamplingLayerDiffusionADDTL` · Menu `EasyUse/PreSampling`

![PreSampling (LayerDiffuse ADDTL) · wiring diagram](../docs-cn/art/node-145.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `foreground_prompt` | `STRING` | Text |
| Required | `background_prompt` | `STRING` | Text |
| Required | `blended_prompt` | `STRING` | Text |
| Optional | `optional_fg_cond` | `CONDITIONING` | Conditioning |
| Optional | `optional_bg_cond` | `CONDITIONING` | Conditioning |
| Optional | `optional_blended_cond` | `CONDITIONING` | Conditioning |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-146"></a>

### PreSampling (LayerDiffuse)

Workflow ID `easy preSamplingLayerDiffusion` · Menu `EasyUse/PreSampling`

![PreSampling (LayerDiffuse) · wiring diagram](../docs-cn/art/node-146.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `method` | `COMBO` | `Attention Injection` / `Conv Injection` / `Everything` / `Foreground` / `Background` |
| Required | `weight` | `FLOAT` | -1 to 3 |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `seed` | `INT` | Integer |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `blended_image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-147"></a>

### PreSampling (NoiseIn)

Workflow ID `easy preSamplingNoiseIn` · Menu `EasyUse/PreSampling`

![PreSampling (NoiseIn) · wiring diagram](../docs-cn/art/node-147.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `seed` | `INT` | Integer |
| Optional | `optional_noise_seed` | `INT` | Connected input |
| Optional | `optional_latent` | `LATENT` | Latent samples |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-148"></a>

### PreSampling (SDTurbo)

Workflow ID `easy preSamplingSdTurbo` · Menu `EasyUse/PreSampling`

![PreSampling (SDTurbo) · wiring diagram](../docs-cn/art/node-148.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `steps` | `INT` | 1 to 10 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `eta` | `FLOAT` | 0.0 to 10.0 |
| Required | `s_noise` | `FLOAT` | 0.0 to 10.0 |
| Required | `upscale_ratio` | `FLOAT` | 0.0 to 16.0 |
| Required | `start_step` | `INT` | 0 to 1000 |
| Required | `end_step` | `INT` | 0 to 1000 |
| Required | `upscale_n_step` | `INT` | 0 to 1000 |
| Required | `unsharp_kernel_size` | `INT` | 1 to 21 |
| Required | `unsharp_sigma` | `FLOAT` | 0.0 to 10.0 |
| Required | `unsharp_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-149"></a>

### easy multiAngle

Workflow ID `easy multiAngle` · Menu `EasyUse/Prompt`

![easy multiAngle · wiring diagram](../docs-cn/art/node-149.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `multi_angle` | `EASY_MULTI_ANGLE` | — |
| Output 1 | `prompt` | `STRING` | List |
| Output 2 | `params` | `EASY_MULTI_ANGLE` | — |

<a name="node-150"></a>

### easy negative

Workflow ID `easy negative` · Menu `EasyUse/Prompt`

![easy negative · wiring diagram](../docs-cn/art/node-150.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `negative` | `STRING` | Text |
| Output 1 | `negative` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)
