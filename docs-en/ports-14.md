# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Pipe -&gt; BasicPipe](#node-131) | `easy pipeToBasicPipe` | 1 / 0 | `BASIC_PIPE` |
| [Pipe Batch Index](#node-132) | `easy pipeBatchIndex` | 3 / 0 | `PIPE_LINE` |
| [Pipe Edit](#node-133) | `easy pipeEdit` | 14 / 8 | `PIPE_LINE` · `MODEL` · `CONDITIONING` … |
| [Pipe Edit Prompt](#node-134) | `easy pipeEditPrompt` | 3 / 0 | `PIPE_LINE` |
| [Pipe In](#node-135) | `easy pipeIn` | 0 / 9 | `PIPE_LINE` |
| [Pipe Out](#node-136) | `easy pipeOut` | 1 / 0 | `PIPE_LINE` · `MODEL` · `CONDITIONING` … |
| [XY Plot](#node-137) | `easy XYPlot` | 7 / 1 | `PIPE_LINE` |
| [XY Plot Advanced](#node-138) | `easy XYPlotAdvanced` | 4 / 3 | `PIPE_LINE` |
| [DynamicThresholdingFull](#node-139) | `dynamicThresholdingFull` | 12 / 0 | `MODEL` |
| [PreSampling](#node-140) | `easy preSampling` | 7 / 2 | `PIPE_LINE` |

<a name="node-131"></a>

### Pipe -&gt; BasicPipe

Workflow ID `easy pipeToBasicPipe` · Menu `EasyUse/Pipe`

![Pipe -> BasicPipe · wiring diagram](../docs-cn/art/node-131.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Output 1 | `basic_pipe` | `BASIC_PIPE` | — |

<a name="node-132"></a>

### Pipe Batch Index

Workflow ID `easy pipeBatchIndex` · Menu `EasyUse/Pipe`

![Pipe Batch Index · wiring diagram](../docs-cn/art/node-132.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `batch_index` | `INT` | 0 to 63 |
| Required | `length` | `INT` | 1 to 64 |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-133"></a>

### Pipe Edit

Workflow ID `easy pipeEdit` · Menu `EasyUse/Pipe`

![Pipe Edit · wiring diagram](../docs-cn/art/node-133.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_skip` | `INT` | -24 to 0 |
| Required | `optional_positive` | `STRING` | Text |
| Required | `positive_token_normalization` | `COMBO` | Dropdown |
| Required | `positive_weight_interpretation` | `COMBO` | Dropdown |
| Required | `optional_negative` | `STRING` | Text |
| Required | `negative_token_normalization` | `COMBO` | Dropdown |
| Required | `negative_weight_interpretation` | `COMBO` | Dropdown |
| Required | `a1111_prompt_style` | `BOOLEAN` | Boolean |
| Required | `conditioning_mode` | `COMBO` | Dropdown |
| Required | `average_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `old_cond_start` | `FLOAT` | 0.0 to 1.0 |
| Required | `old_cond_end` | `FLOAT` | 0.0 to 1.0 |
| Required | `new_cond_start` | `FLOAT` | 0.0 to 1.0 |
| Required | `new_cond_end` | `FLOAT` | 0.0 to 1.0 |
| Optional | `pipe` | `PIPE_LINE` | — |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `pos` | `CONDITIONING` | Conditioning |
| Optional | `neg` | `CONDITIONING` | Conditioning |
| Optional | `latent` | `LATENT` | Latent samples |
| Optional | `vae` | `VAE` | VAE |
| Optional | `clip` | `CLIP` | Text encoder |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `pos` | `CONDITIONING` | Conditioning |
| Output 4 | `neg` | `CONDITIONING` | Conditioning |
| Output 5 | `latent` | `LATENT` | Latent samples |
| Output 6 | `vae` | `VAE` | VAE |
| Output 7 | `clip` | `CLIP` | Text encoder |
| Output 8 | `image` | `IMAGE` | Image batch |

<a name="node-134"></a>

### Pipe Edit Prompt

Workflow ID `easy pipeEditPrompt` · Menu `EasyUse/Pipe`

![Pipe Edit Prompt · wiring diagram](../docs-cn/art/node-134.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `positive` | `STRING` | Text |
| Required | `negative` | `STRING` | Text |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-135"></a>

### Pipe In

Workflow ID `easy pipeIn` · Menu `EasyUse/Pipe`

![Pipe In · wiring diagram](../docs-cn/art/node-135.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `pipe` | `PIPE_LINE` | — |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `pos` | `CONDITIONING` | Conditioning |
| Optional | `neg` | `CONDITIONING` | Conditioning |
| Optional | `latent` | `LATENT` | Latent samples |
| Optional | `vae` | `VAE` | VAE |
| Optional | `clip` | `CLIP` | Text encoder |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `xyPlot` | `XYPLOT` | — |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-136"></a>

### Pipe Out

Workflow ID `easy pipeOut` · Menu `EasyUse/Pipe`

![Pipe Out · wiring diagram](../docs-cn/art/node-136.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `pos` | `CONDITIONING` | Conditioning |
| Output 4 | `neg` | `CONDITIONING` | Conditioning |
| Output 5 | `latent` | `LATENT` | Latent samples |
| Output 6 | `vae` | `VAE` | VAE |
| Output 7 | `clip` | `CLIP` | Text encoder |
| Output 8 | `image` | `IMAGE` | Image batch |
| Output 9 | `seed` | `INT` | Integer |

<a name="node-137"></a>

### XY Plot

Workflow ID `easy XYPlot` · Menu `EasyUse/Pipe`

![XY Plot · wiring diagram](../docs-cn/art/node-137.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `grid_spacing` | `INT` | 0 to 500 |
| Required | `output_individuals` | `COMBO` | Dropdown |
| Required | `flip_xy` | `COMBO` | Dropdown |
| Required | `x_axis` | `COMBO` | Dropdown |
| Required | `x_values` | `STRING` | Text |
| Required | `y_axis` | `COMBO` | Dropdown |
| Required | `y_values` | `STRING` | Text |
| Optional | `pipe` | `PIPE_LINE` | — |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-138"></a>

### XY Plot Advanced

Workflow ID `easy XYPlotAdvanced` · Menu `EasyUse/Pipe`

![XY Plot Advanced · wiring diagram](../docs-cn/art/node-138.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `grid_spacing` | `INT` | 0 to 500 |
| Required | `output_individuals` | `COMBO` | Dropdown |
| Required | `flip_xy` | `COMBO` | Dropdown |
| Optional | `X` | `X_Y` | — |
| Optional | `Y` | `X_Y` | — |
| Optional | `font` | `COMBO` | Dropdown |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-139"></a>

### DynamicThresholdingFull

Workflow ID `dynamicThresholdingFull` · Menu `EasyUse/PreSampling`

![DynamicThresholdingFull · wiring diagram](../docs-cn/art/node-139.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `mimic_scale` | `FLOAT` | 0.0 to 100.0 |
| Required | `threshold_percentile` | `FLOAT` | 0.0 to 1.0 |
| Required | `mimic_mode` | `COMBO` | Dropdown |
| Required | `mimic_scale_min` | `FLOAT` | 0.0 to 100.0 |
| Required | `cfg_mode` | `COMBO` | Dropdown |
| Required | `cfg_scale_min` | `FLOAT` | 0.0 to 100.0 |
| Required | `sched_val` | `FLOAT` | 0.0 to 100.0 |
| Required | `separate_feature_channels` | `COMBO` | Dropdown |
| Required | `scaling_startpoint` | `COMBO` | Dropdown |
| Required | `variability_measure` | `COMBO` | Dropdown |
| Required | `interpolate_phi` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-140"></a>

### PreSampling

Workflow ID `easy preSampling` · Menu `EasyUse/PreSampling`

![PreSampling · wiring diagram](../docs-cn/art/node-140.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `seed` | `INT` | Integer |
| Optional | `image_to_latent` | `IMAGE` | Image batch |
| Optional | `latent` | `LATENT` | Latent samples |
| Output 1 | `pipe` | `PIPE_LINE` | — |

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)
