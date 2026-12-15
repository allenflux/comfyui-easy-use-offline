# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Show Loader Settings Names](#node-181) | `easy showLoaderSettingsNames` | 1 / 0 | `STRING` |
| [Table Editor](#node-182) | `easy tableEditor` | 1 / 0 | `STRING` · `IMAGE` |
| [XY Inputs: CFG Scale //EasyUse](#node-183) | `easy XYInputs: CFG Scale` | 3 / 0 | `X_Y` |
| [XY Inputs: Checkpoint //EasyUse](#node-184) | `easy XYInputs: Checkpoint` | 32 / 1 | `X_Y` |
| [XY Inputs: Controlnet //EasyUse](#node-185) | `easy XYInputs: ControlNet` | 13 / 1 | `X_Y` |
| [XY Inputs: Denoise //EasyUse](#node-186) | `easy XYInputs: Denoise` | 3 / 0 | `X_Y` |
| [XY Inputs: Diffusion Model //EasyUse](#node-187) | `easy XYInputs: DiffusionModel` | 31 / 0 | `X_Y` |
| [XY Inputs: Flux Guidance //EasyUse](#node-188) | `easy XYInputs: FluxGuidance` | 3 / 0 | `X_Y` |
| [XY Inputs: Lora //EasyUse](#node-189) | `easy XYInputs: Lora` | 34 / 2 | `X_Y` |
| [XY Inputs: ModelMergeBlocks //EasyUse](#node-190) | `easy XYInputs: ModelMergeBlocks` | 5 / 0 | `X_Y` |

<a name="node-181"></a>

### Show Loader Settings Names

Workflow ID `easy showLoaderSettingsNames` · Menu `EasyUse/Util`

![Show Loader Settings Names · wiring diagram](../docs-cn/art/node-181.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Output 1 | `ckpt_name` | `STRING` | Text |
| Output 2 | `vae_name` | `STRING` | Text |
| Output 3 | `lora_name` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-182"></a>

### Table Editor

Workflow ID `easy tableEditor` · Menu `EasyUse/Util`

![Table Editor · wiring diagram](../docs-cn/art/node-182.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `table_data` | `EASY_TABLE_EDITOR` | — |
| Output 1 | `markdown` | `STRING` | Text |
| Output 2 | `image` | `IMAGE` | Image batch |

<a name="node-183"></a>

### XY Inputs: CFG Scale //EasyUse

Workflow ID `easy XYInputs: CFG Scale` · Menu `EasyUse/XY Inputs`

![XY Inputs: CFG Scale //EasyUse · wiring diagram](../docs-cn/art/node-183.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch_count` | `INT` | 0 to 50 |
| Required | `first_cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `last_cfg` | `FLOAT` | 0.0 to 100.0 |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-184"></a>

### XY Inputs: Checkpoint //EasyUse

Workflow ID `easy XYInputs: Checkpoint` · Menu `EasyUse/XY Inputs`

![XY Inputs: Checkpoint //EasyUse · wiring diagram](../docs-cn/art/node-184.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_mode` | `COMBO` | Dropdown |
| Required | `ckpt_count` | `INT` | 0 to 10 |
| Required | `ckpt_name_1` | `COMBO` | Dropdown |
| Required | `clip_skip_1` | `INT` | -24 to -1 |
| Required | `vae_name_1` | `COMBO` | Dropdown |
| Required | `ckpt_name_2` | `COMBO` | Dropdown |
| Required | `clip_skip_2` | `INT` | -24 to -1 |
| Required | `vae_name_2` | `COMBO` | Dropdown |
| Required | `ckpt_name_3` | `COMBO` | Dropdown |
| Required | `clip_skip_3` | `INT` | -24 to -1 |
| Required | `vae_name_3` | `COMBO` | Dropdown |
| Required | `ckpt_name_4` | `COMBO` | Dropdown |
| Required | `clip_skip_4` | `INT` | -24 to -1 |
| Required | `vae_name_4` | `COMBO` | Dropdown |
| Required | `ckpt_name_5` | `COMBO` | Dropdown |
| Required | `clip_skip_5` | `INT` | -24 to -1 |
| Required | `vae_name_5` | `COMBO` | Dropdown |
| Required | `ckpt_name_6` | `COMBO` | Dropdown |
| Required | `clip_skip_6` | `INT` | -24 to -1 |
| Required | `vae_name_6` | `COMBO` | Dropdown |
| Required | `ckpt_name_7` | `COMBO` | Dropdown |
| Required | `clip_skip_7` | `INT` | -24 to -1 |
| Required | `vae_name_7` | `COMBO` | Dropdown |
| Required | `ckpt_name_8` | `COMBO` | Dropdown |
| Required | `clip_skip_8` | `INT` | -24 to -1 |
| Required | `vae_name_8` | `COMBO` | Dropdown |
| Required | `ckpt_name_9` | `COMBO` | Dropdown |
| Required | `clip_skip_9` | `INT` | -24 to -1 |
| Required | `vae_name_9` | `COMBO` | Dropdown |
| Required | `ckpt_name_10` | `COMBO` | Dropdown |
| Required | `clip_skip_10` | `INT` | -24 to -1 |
| Required | `vae_name_10` | `COMBO` | Dropdown |
| Optional | `optional_lora_stack` | `LORA_STACK` | — |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-185"></a>

### XY Inputs: Controlnet //EasyUse

Workflow ID `easy XYInputs: ControlNet` · Menu `EasyUse/XY Inputs`

![XY Inputs: Controlnet //EasyUse · wiring diagram](../docs-cn/art/node-185.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `control_net_name` | `COMBO` | Dropdown |
| Required | `image` | `IMAGE` | Image batch |
| Required | `target_parameter` | `COMBO` | Dropdown |
| Required | `batch_count` | `INT` | 1 to 30 |
| Required | `first_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `last_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `first_start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `last_start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `first_end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `last_end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `control_net` | `CONTROL_NET` | ControlNet |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-186"></a>

### XY Inputs: Denoise //EasyUse

Workflow ID `easy XYInputs: Denoise` · Menu `EasyUse/XY Inputs`

![XY Inputs: Denoise //EasyUse · wiring diagram](../docs-cn/art/node-186.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch_count` | `INT` | 0 to 50 |
| Required | `first_denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `last_denoise` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-187"></a>

### XY Inputs: Diffusion Model //EasyUse

Workflow ID `easy XYInputs: DiffusionModel` · Menu `EasyUse/XY Inputs`

![XY Inputs: Diffusion Model //EasyUse · wiring diagram](../docs-cn/art/node-187.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_count` | `INT` | 0 to 10 |
| Required | `model_name_1` | `COMBO` | Dropdown |
| Required | `clip_name_1` | `COMBO` | Dropdown |
| Required | `vae_name_1` | `COMBO` | Dropdown |
| Required | `model_name_2` | `COMBO` | Dropdown |
| Required | `clip_name_2` | `COMBO` | Dropdown |
| Required | `vae_name_2` | `COMBO` | Dropdown |
| Required | `model_name_3` | `COMBO` | Dropdown |
| Required | `clip_name_3` | `COMBO` | Dropdown |
| Required | `vae_name_3` | `COMBO` | Dropdown |
| Required | `model_name_4` | `COMBO` | Dropdown |
| Required | `clip_name_4` | `COMBO` | Dropdown |
| Required | `vae_name_4` | `COMBO` | Dropdown |
| Required | `model_name_5` | `COMBO` | Dropdown |
| Required | `clip_name_5` | `COMBO` | Dropdown |
| Required | `vae_name_5` | `COMBO` | Dropdown |
| Required | `model_name_6` | `COMBO` | Dropdown |
| Required | `clip_name_6` | `COMBO` | Dropdown |
| Required | `vae_name_6` | `COMBO` | Dropdown |
| Required | `model_name_7` | `COMBO` | Dropdown |
| Required | `clip_name_7` | `COMBO` | Dropdown |
| Required | `vae_name_7` | `COMBO` | Dropdown |
| Required | `model_name_8` | `COMBO` | Dropdown |
| Required | `clip_name_8` | `COMBO` | Dropdown |
| Required | `vae_name_8` | `COMBO` | Dropdown |
| Required | `model_name_9` | `COMBO` | Dropdown |
| Required | `clip_name_9` | `COMBO` | Dropdown |
| Required | `vae_name_9` | `COMBO` | Dropdown |
| Required | `model_name_10` | `COMBO` | Dropdown |
| Required | `clip_name_10` | `COMBO` | Dropdown |
| Required | `vae_name_10` | `COMBO` | Dropdown |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-188"></a>

### XY Inputs: Flux Guidance //EasyUse

Workflow ID `easy XYInputs: FluxGuidance` · Menu `EasyUse/XY Inputs`

![XY Inputs: Flux Guidance //EasyUse · wiring diagram](../docs-cn/art/node-188.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch_count` | `INT` | 0 to 50 |
| Required | `first_guidance` | `FLOAT` | 0.0 to 100.0 |
| Required | `last_guidance` | `FLOAT` | 0.0 to 100.0 |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-189"></a>

### XY Inputs: Lora //EasyUse

Workflow ID `easy XYInputs: Lora` · Menu `EasyUse/XY Inputs`

![XY Inputs: Lora //EasyUse · wiring diagram](../docs-cn/art/node-189.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_mode` | `COMBO` | Dropdown |
| Required | `lora_count` | `INT` | 0 to 10 |
| Required | `model_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_name_1` | `COMBO` | Dropdown |
| Required | `model_str_1` | `FLOAT` | -10.0 to 10.0 |
| Required | `clip_str_1` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_name_2` | `COMBO` | Dropdown |
| Required | `model_str_2` | `FLOAT` | -10.0 to 10.0 |
| Required | `clip_str_2` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_name_3` | `COMBO` | Dropdown |
| Required | `model_str_3` | `FLOAT` | -10.0 to 10.0 |
| Required | `clip_str_3` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_name_4` | `COMBO` | Dropdown |
| Required | `model_str_4` | `FLOAT` | -10.0 to 10.0 |
| Required | `clip_str_4` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_name_5` | `COMBO` | Dropdown |
| Required | `model_str_5` | `FLOAT` | -10.0 to 10.0 |
| Required | `clip_str_5` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_name_6` | `COMBO` | Dropdown |
| Required | `model_str_6` | `FLOAT` | -10.0 to 10.0 |
| Required | `clip_str_6` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_name_7` | `COMBO` | Dropdown |
| Required | `model_str_7` | `FLOAT` | -10.0 to 10.0 |
| Required | `clip_str_7` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_name_8` | `COMBO` | Dropdown |
| Required | `model_str_8` | `FLOAT` | -10.0 to 10.0 |
| Required | `clip_str_8` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_name_9` | `COMBO` | Dropdown |
| Required | `model_str_9` | `FLOAT` | -10.0 to 10.0 |
| Required | `clip_str_9` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_name_10` | `COMBO` | Dropdown |
| Required | `model_str_10` | `FLOAT` | -10.0 to 10.0 |
| Required | `clip_str_10` | `FLOAT` | -10.0 to 10.0 |
| Optional | `optional_lora_stack` | `LORA_STACK` | — |
| Optional | `display_trigger_word` | `BOOLEAN` | Boolean |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-190"></a>

### XY Inputs: ModelMergeBlocks //EasyUse

Workflow ID `easy XYInputs: ModelMergeBlocks` · Menu `EasyUse/XY Inputs`

![XY Inputs: ModelMergeBlocks //EasyUse · wiring diagram](../docs-cn/art/node-190.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name_1` | `COMBO` | Dropdown |
| Required | `ckpt_name_2` | `COMBO` | Dropdown |
| Required | `vae_use` | `COMBO` | Dropdown |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `values` | `STRING` | Text |
| Output 1 | `X or Y` | `X_Y` | — |

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)
