# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy portraitMaster](#node-151) | `easy portraitMaster` | 40 / 0 | `STRING` |
| [easy positive](#node-152) | `easy positive` | 1 / 0 | `STRING` |
| [easy prompt](#node-153) | `easy prompt` | 8 / 0 | `STRING` |
| [easy promptAwait](#node-154) | `easy promptAwait` | 3 / 1 | `*` · `STRING` · `BOOLEAN` … |
| [easy promptConcat](#node-155) | `easy promptConcat` | 0 / 3 | `STRING` |
| [easy promptLine](#node-156) | `easy promptLine` | 4 / 0 | `STRING` · `COMBO` |
| [easy promptList](#node-157) | `easy promptList` | 5 / 1 | `LIST` · `STRING` |
| [easy promptReplace](#node-158) | `easy promptReplace` | 1 / 6 | `STRING` |
| [easy stylesSelector](#node-159) | `easy stylesSelector` | 1 / 3 | `STRING` |
| [easy wildcards](#node-160) | `easy wildcards` | 5 / 0 | `STRING` |

<a name="node-151"></a>

### easy portraitMaster

Workflow ID `easy portraitMaster` · Menu `EasyUse/Prompt`

![easy portraitMaster · wiring diagram](../docs-cn/art/node-151.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `shot` | `COMBO` | Dropdown |
| Required | `shot_weight` | `FLOAT` | 0 to 1.95 |
| Required | `gender` | `COMBO` | Dropdown |
| Required | `age` | `INT` | 18 to 90 |
| Required | `nationality_1` | `COMBO` | Dropdown |
| Required | `nationality_2` | `COMBO` | Dropdown |
| Required | `nationality_mix` | `FLOAT` | 0 to 1.95 |
| Required | `body_type` | `COMBO` | Dropdown |
| Required | `body_type_weight` | `FLOAT` | 0 to 1.95 |
| Required | `model_pose` | `COMBO` | Dropdown |
| Required | `eyes_color` | `COMBO` | Dropdown |
| Required | `facial_expression` | `COMBO` | Dropdown |
| Required | `facial_expression_weight` | `FLOAT` | 0 to 1.95 |
| Required | `face_shape` | `COMBO` | Dropdown |
| Required | `face_shape_weight` | `FLOAT` | 0 to 1.95 |
| Required | `facial_asymmetry` | `FLOAT` | 0 to 1.95 |
| Required | `hair_style` | `COMBO` | Dropdown |
| Required | `hair_color` | `COMBO` | Dropdown |
| Required | `disheveled` | `FLOAT` | 0 to 1.95 |
| Required | `beard` | `COMBO` | Dropdown |
| Required | `skin_details` | `FLOAT` | 0 to 1.95 |
| Required | `skin_pores` | `FLOAT` | 0 to 1.95 |
| Required | `dimples` | `FLOAT` | 0 to 1.95 |
| Required | `freckles` | `FLOAT` | 0 to 1.95 |
| Required | `moles` | `FLOAT` | 0 to 1.95 |
| Required | `skin_imperfections` | `FLOAT` | 0 to 1.95 |
| Required | `skin_acne` | `FLOAT` | 0 to 1.95 |
| Required | `tanned_skin` | `FLOAT` | 0 to 1.95 |
| Required | `eyes_details` | `FLOAT` | 0 to 1.95 |
| Required | `iris_details` | `FLOAT` | 0 to 1.95 |
| Required | `circular_iris` | `FLOAT` | 0 to 1.95 |
| Required | `circular_pupil` | `FLOAT` | 0 to 1.95 |
| Required | `light_type` | `COMBO` | Dropdown |
| Required | `light_direction` | `COMBO` | Dropdown |
| Required | `light_weight` | `FLOAT` | 0 to 1.95 |
| Required | `photorealism_improvement` | `COMBO` | Dropdown |
| Required | `prompt_start` | `STRING` | Text |
| Required | `prompt_additional` | `STRING` | Text |
| Required | `prompt_end` | `STRING` | Text |
| Required | `negative_prompt` | `STRING` | Text |
| Output 1 | `positive` | `STRING` | Text |
| Output 2 | `negative` | `STRING` | Text |

<a name="node-152"></a>

### easy positive

Workflow ID `easy positive` · Menu `EasyUse/Prompt`

![easy positive · wiring diagram](../docs-cn/art/node-152.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `STRING` | Text |
| Output 1 | `positive` | `STRING` | Text |

<a name="node-153"></a>

### easy prompt

Workflow ID `easy prompt` · Menu `EasyUse/Prompt`

![easy prompt · wiring diagram](../docs-cn/art/node-153.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `prefix` | `COMBO` | Dropdown |
| Required | `subject` | `COMBO` | Dropdown |
| Required | `action` | `COMBO` | Dropdown |
| Required | `clothes` | `COMBO` | Dropdown |
| Required | `environment` | `COMBO` | Dropdown |
| Required | `background` | `COMBO` | Dropdown |
| Required | `nsfw` | `COMBO` | Dropdown |
| Output 1 | `prompt` | `STRING` | Text |

<a name="node-154"></a>

### easy promptAwait

Workflow ID `easy promptAwait` · Menu `EasyUse/Prompt`

![easy promptAwait · wiring diagram](../docs-cn/art/node-154.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `now` | `*` | Wildcard |
| Required | `prompt` | `STRING` | Text |
| Required | `toolbar` | `EASY_PROMPT_AWAIT_BAR` | — |
| Optional | `prev` | `*` | Wildcard |
| Output 1 | `output` | `*` | Wildcard |
| Output 2 | `prompt` | `STRING` | Text |
| Output 3 | `continue` | `BOOLEAN` | Boolean |
| Output 4 | `seed` | `INT` | Integer |

<a name="node-155"></a>

### easy promptConcat

Workflow ID `easy promptConcat` · Menu `EasyUse/Prompt`

![easy promptConcat · wiring diagram](../docs-cn/art/node-155.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `prompt1` | `STRING` | Connected input |
| Optional | `prompt2` | `STRING` | Connected input |
| Optional | `separator` | `STRING` | Text |
| Output 1 | `prompt` | `STRING` | Text |

<a name="node-156"></a>

### easy promptLine

Workflow ID `easy promptLine` · Menu `EasyUse/Prompt`

![easy promptLine · wiring diagram](../docs-cn/art/node-156.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `start_index` | `INT` | 0 to 9999 |
| Required | `max_rows` | `INT` | 1 to 9999 |
| Required | `remove_empty_lines` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | List |
| Output 2 | `COMBO` | `COMBO` | List |

<a name="node-157"></a>

### easy promptList

Workflow ID `easy promptList` · Menu `EasyUse/Prompt`

![easy promptList · wiring diagram](../docs-cn/art/node-157.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt_1` | `STRING` | Text |
| Required | `prompt_2` | `STRING` | Text |
| Required | `prompt_3` | `STRING` | Text |
| Required | `prompt_4` | `STRING` | Text |
| Required | `prompt_5` | `STRING` | Text |
| Optional | `optional_prompt_list` | `LIST` | — |
| Output 1 | `prompt_list` | `LIST` | — |
| Output 2 | `prompt_strings` | `STRING` | List |

<a name="node-158"></a>

### easy promptReplace

Workflow ID `easy promptReplace` · Menu `EasyUse/Prompt`

![easy promptReplace · wiring diagram](../docs-cn/art/node-158.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Connected input |
| Optional | `find1` | `STRING` | Text |
| Optional | `replace1` | `STRING` | Text |
| Optional | `find2` | `STRING` | Text |
| Optional | `replace2` | `STRING` | Text |
| Optional | `find3` | `STRING` | Text |
| Optional | `replace3` | `STRING` | Text |
| Output 1 | `prompt` | `STRING` | Text |

<a name="node-159"></a>

### easy stylesSelector

Workflow ID `easy stylesSelector` · Menu `EasyUse/Prompt`

![easy stylesSelector · wiring diagram](../docs-cn/art/node-159.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `styles` | `COMBO` | Dropdown |
| Optional | `positive` | `STRING` | Connected input |
| Optional | `negative` | `STRING` | Connected input |
| Optional | `select_styles` | `EASY_PROMPT_STYLES` | — |
| Output 1 | `positive` | `STRING` | Text |
| Output 2 | `negative` | `STRING` | Text |

<a name="node-160"></a>

### easy wildcards

Workflow ID `easy wildcards` · Menu `EasyUse/Prompt`

![easy wildcards · wiring diagram](../docs-cn/art/node-160.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `Select to add LoRA` | `COMBO` | Dropdown |
| Required | `Select to add Wildcard` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `multiline_mode` | `BOOLEAN` | Boolean |
| Output 1 | `text` | `STRING` | List |
| Output 2 | `populated_text` | `STRING` | List |

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)
