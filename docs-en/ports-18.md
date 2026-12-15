# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [EasyKSampler (Tiled Decode)](#node-171) | `easy kSamplerTiled` | 5 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyUnSampler](#node-172) | `easy unSampler` | 6 / 5 | `PIPE_LINE` · `LATENT` |
| [EasyGlobalSeed](#node-173) | `easy globalSeed` | 4 / 0 | Output node |
| [EasySeed](#node-174) | `easy seed` | 1 / 0 | `INT` |
| [EasySeedList](#node-175) | `easy seedList` | 5 / 0 | `INT` |
| [Human Segmentation](#node-176) | `easy humanSegmentation` | 5 / 0 | `IMAGE` · `MASK` · `BBOX` |
| [Ckpt Names](#node-177) | `easy ckptNames` | 1 / 0 | `*` |
| [ControlNet Names](#node-178) | `easy controlnetNames` | 1 / 0 | `*` |
| [Easy Slider Control](#node-179) | `easy sliderControl` | 2 / 0 | `STRING` |
| [Lora Names](#node-180) | `easy loraNames` | 1 / 0 | `*` |

<a name="node-171"></a>

### EasyKSampler (Tiled Decode)

Workflow ID `easy kSamplerTiled` · Menu `EasyUse/Sampler`

![EasyKSampler (Tiled Decode) · wiring diagram](../docs-cn/art/node-171.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `tile_size` | `INT` | 320 to 4096 |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-172"></a>

### EasyUnSampler

Workflow ID `easy unSampler` · Menu `EasyUse/Sampler`

![EasyUnSampler · wiring diagram](../docs-cn/art/node-172.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `end_at_step` | `INT` | 0 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `normalize` | `COMBO` | Dropdown |
| Optional | `pipe` | `PIPE_LINE` | — |
| Optional | `optional_model` | `MODEL` | Diffusion model |
| Optional | `optional_positive` | `CONDITIONING` | Conditioning |
| Optional | `optional_negative` | `CONDITIONING` | Conditioning |
| Optional | `optional_latent` | `LATENT` | Latent samples |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `latent` | `LATENT` | Latent samples |

<a name="node-173"></a>

### EasyGlobalSeed

Workflow ID `easy globalSeed` · Menu `EasyUse/Seed`

![EasyGlobalSeed · wiring diagram](../docs-cn/art/node-173.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `INT` | Integer |
| Required | `mode` | `BOOLEAN` | Boolean |
| Required | `action` | `COMBO` | Dropdown |
| Required | `last_seed` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-174"></a>

### EasySeed

Workflow ID `easy seed` · Menu `EasyUse/Seed`

![EasySeed · wiring diagram](../docs-cn/art/node-174.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Output 1 | `seed` | `INT` | Integer |

<a name="node-175"></a>

### EasySeedList

Workflow ID `easy seedList` · Menu `EasyUse/Seed`

![EasySeedList · wiring diagram](../docs-cn/art/node-175.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `min_num` | `INT` | Integer |
| Required | `max_num` | `INT` | Integer |
| Required | `method` | `COMBO` | `random` / `increment` / `decrement` |
| Required | `total` | `INT` | 1 to 100000 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `seed` | `INT` | Integer |
| Output 2 | `total` | `INT` | Integer |

<a name="node-176"></a>

### Human Segmentation

Workflow ID `easy humanSegmentation` · Menu `EasyUse/Segmentation`

![Human Segmentation · wiring diagram](../docs-cn/art/node-176.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | Dropdown |
| Required | `confidence` | `FLOAT` | 0.05 to 0.95 |
| Required | `crop_multi` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_components` | `EASY_COMBO` | — |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `bbox` | `BBOX` | — |

<a name="node-177"></a>

### Ckpt Names

Workflow ID `easy ckptNames` · Menu `EasyUse/Util`

![Ckpt Names · wiring diagram](../docs-cn/art/node-177.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Output 1 | `ckpt_name` | `*` | Wildcard |

<a name="node-178"></a>

### ControlNet Names

Workflow ID `easy controlnetNames` · Menu `EasyUse/Util`

![ControlNet Names · wiring diagram](../docs-cn/art/node-178.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `controlnet_name` | `COMBO` | Dropdown |
| Output 1 | `controlnet_name` | `*` | Wildcard |

<a name="node-179"></a>

### Easy Slider Control

Workflow ID `easy sliderControl` · Menu `EasyUse/Util`

![Easy Slider Control · wiring diagram](../docs-cn/art/node-179.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model_type` | `COMBO` | Dropdown |
| Output 1 | `layer_weights` | `STRING` | Text |

<a name="node-180"></a>

### Lora Names

Workflow ID `easy loraNames` · Menu `EasyUse/Util`

![Lora Names · wiring diagram](../docs-cn/art/node-180.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_name` | `COMBO` | Dropdown |
| Output 1 | `lora_name` | `*` | Wildcard |

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)
