# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-20.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [InjectNoiseToLatent (🚫Deprecated)](#node-201) | `easy injectNoiseToLatent` | 3 / 7 | `LATENT` |
| [LatentCompositeMaskedWithCond (🚫Deprecated)](#node-202) | `easy latentCompositeMaskedWithCond` | 7 / 0 | `PIPE_LINE` · `LATENT` · `CONDITIONING` |
| [LatentNoisy (🚫Deprecated)](#node-203) | `easy latentNoisy` | 7 / 3 | `PIPE_LINE` · `LATENT` · `FLOAT` |
| [PoseEditor (🚫Deprecated)](#node-204) | `easy poseEditor` | 1 / 0 | No outputs |
| [SaveImageLazy (🚫Deprecated)](#node-205) | `easy saveImageLazy` | 3 / 0 | `IMAGE` |
| [SaveTextLazy (🚫Deprecated)](#node-206) | `easy saveTextLazy` | 5 / 1 | `STRING` · `IMAGE` |
| [Show Spent Time (🚫Deprecated)](#node-207) | `easy showSpentTime` | 1 / 0 | Output node |
| [ShowAnythingLazy (🚫Deprecated)](#node-208) | `easy showAnythingLazy` | 0 / 1 | `*` |
| [StableDiffusion3API (🚫Deprecated)](#node-209) | `easy stableDiffusion3API` | 6 / 1 | `IMAGE` |
| [Load Images For Loop](#node-210) | `easy loadImagesForLoop` | 1 / 4 | `FLOW_CONTROL` · `INT` · `IMAGE` … |

<a name="node-201"></a>

### InjectNoiseToLatent (🚫Deprecated)

Workflow ID `easy injectNoiseToLatent` · Menu `EasyUse/🚫 Deprecated`

![InjectNoiseToLatent (🚫Deprecated) · wiring diagram](../docs-cn/art/node-201.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `strength` | `FLOAT` | 0.0 to 200.0 |
| Required | `normalize` | `BOOLEAN` | Boolean |
| Required | `average` | `BOOLEAN` | Boolean |
| Optional | `pipe_to_noise` | `PIPE_LINE` | — |
| Optional | `image_to_latent` | `IMAGE` | Image batch |
| Optional | `latent` | `LATENT` | Latent samples |
| Optional | `noise` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `mix_randn_amount` | `FLOAT` | 0.0 to 1000.0 |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-202"></a>

### LatentCompositeMaskedWithCond (🚫Deprecated)

Workflow ID `easy latentCompositeMaskedWithCond` · Menu `EasyUse/🚫 Deprecated`

![LatentCompositeMaskedWithCond (🚫Deprecated) · wiring diagram](../docs-cn/art/node-202.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `text_combine` | `LIST` | — |
| Required | `source_latent` | `LATENT` | Latent samples |
| Required | `source_mask` | `MASK` | Mask |
| Required | `destination_mask` | `MASK` | Mask |
| Required | `text_combine_mode` | `COMBO` | Dropdown |
| Required | `replace_text` | `STRING` | Text |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `latent` | `LATENT` | Latent samples |
| Output 3 | `conditioning` | `CONDITIONING` | List |

<a name="node-203"></a>

### LatentNoisy (🚫Deprecated)

Workflow ID `easy latentNoisy` · Menu `EasyUse/🚫 Deprecated`

![LatentNoisy (🚫Deprecated) · wiring diagram](../docs-cn/art/node-203.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | 0 to 10000 |
| Required | `start_at_step` | `INT` | 0 to 10000 |
| Required | `end_at_step` | `INT` | 1 to 10000 |
| Required | `source` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Optional | `pipe` | `PIPE_LINE` | — |
| Optional | `optional_model` | `MODEL` | Diffusion model |
| Optional | `optional_latent` | `LATENT` | Latent samples |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `latent` | `LATENT` | Latent samples |
| Output 3 | `sigma` | `FLOAT` | Float |

<a name="node-204"></a>

### PoseEditor (🚫Deprecated)

Workflow ID `easy poseEditor` · Menu `EasyUse/🚫 Deprecated`

![PoseEditor (🚫Deprecated) · wiring diagram](../docs-cn/art/node-204.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `STRING` | Text |

<a name="node-205"></a>

### SaveImageLazy (🚫Deprecated)

Workflow ID `easy saveImageLazy` · Menu `EasyUse/🚫 Deprecated`

![SaveImageLazy (🚫Deprecated) · wiring diagram](../docs-cn/art/node-205.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `save_metadata` | `BOOLEAN` | Boolean |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-206"></a>

### SaveTextLazy (🚫Deprecated)

Workflow ID `easy saveTextLazy` · Menu `EasyUse/🚫 Deprecated`

![SaveTextLazy (🚫Deprecated) · wiring diagram](../docs-cn/art/node-206.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `output_file_path` | `STRING` | Text |
| Required | `file_name` | `STRING` | Text |
| Required | `file_extension` | `COMBO` | Dropdown |
| Required | `overwrite` | `BOOLEAN` | Boolean |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `text` | `STRING` | Text |
| Output 2 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-207"></a>

### Show Spent Time (🚫Deprecated)

Workflow ID `easy showSpentTime` · Menu `EasyUse/🚫 Deprecated`

![Show Spent Time (🚫Deprecated) · wiring diagram](../docs-cn/art/node-207.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |

This node can serve as a workflow output.

<a name="node-208"></a>

### ShowAnythingLazy (🚫Deprecated)

Workflow ID `easy showAnythingLazy` · Menu `EasyUse/🚫 Deprecated`

![ShowAnythingLazy (🚫Deprecated) · wiring diagram](../docs-cn/art/node-208.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `anything` | `*` | Wildcard |
| Output 1 | `output` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-209"></a>

### StableDiffusion3API (🚫Deprecated)

Workflow ID `easy stableDiffusion3API` · Menu `EasyUse/🚫 Deprecated`

![StableDiffusion3API (🚫Deprecated) · wiring diagram](../docs-cn/art/node-209.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `STRING` | Text |
| Required | `negative` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Optional | `optional_image` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-210"></a>

### Load Images For Loop

Workflow ID `easy loadImagesForLoop` · Menu `image`

![Load Images For Loop · wiring diagram](../docs-cn/art/node-210.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `directory` | `STRING` | Text |
| Optional | `start_index` | `INT` | Integer |
| Optional | `limit` | `INT` | -1 to 10000 |
| Optional | `initial_value1` | `*` | Wildcard |
| Optional | `initial_value2` | `*` | Wildcard |
| Output 1 | `flow` | `FLOW_CONTROL` | — |
| Output 2 | `index` | `INT` | Integer |
| Output 3 | `image` | `IMAGE` | Image batch |
| Output 4 | `mask` | `MASK` | Mask |
| Output 5 | `name` | `STRING` | Text |
| Output 6 | `value1` | `*` | Wildcard |
| Output 7 | `value2` | `*` | Wildcard |

[Node index](nodes.md) · [Previous](ports-20.md)
