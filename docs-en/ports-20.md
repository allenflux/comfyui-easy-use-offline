# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [XY Inputs: NegCond //EasyUse](#node-191) | `easy XYInputs: NegativeCond` | 0 / 4 | `X_Y` |
| [XY Inputs: NegCondList //EasyUse](#node-192) | `easy XYInputs: NegativeCondList` | 1 / 0 | `X_Y` |
| [XY Inputs: PosCond //EasyUse](#node-193) | `easy XYInputs: PositiveCond` | 0 / 4 | `X_Y` |
| [XY Inputs: PosCondList //EasyUse](#node-194) | `easy XYInputs: PositiveCondList` | 1 / 0 | `X_Y` |
| [XY Inputs: PromptSR //EasyUse](#node-195) | `easy XYInputs: PromptSR` | 33 / 0 | `X_Y` |
| [XY Inputs: Sampler/Scheduler //EasyUse](#node-196) | `easy XYInputs: Sampler/Scheduler` | 62 / 0 | `X_Y` |
| [XY Inputs: Seeds++ Batch //EasyUse](#node-197) | `easy XYInputs: Seeds++ Batch` | 1 / 0 | `X_Y` |
| [XY Inputs: Steps //EasyUse](#node-198) | `easy XYInputs: Steps` | 8 / 0 | `X_Y` |
| [If (🚫Deprecated)](#node-199) | `easy if` | 3 / 0 | `*` |
| [ImageToMask (🚫Deprecated)](#node-200) | `easy imageToMask` | 2 / 0 | `MASK` |

<a name="node-191"></a>

### XY Inputs: NegCond //EasyUse

Workflow ID `easy XYInputs: NegativeCond` · Menu `EasyUse/XY Inputs`

![XY Inputs: NegCond //EasyUse · wiring diagram](../docs-cn/art/node-191.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `negative_1` | `CONDITIONING` | Conditioning |
| Optional | `negative_2` | `CONDITIONING` | Conditioning |
| Optional | `negative_3` | `CONDITIONING` | Conditioning |
| Optional | `negative_4` | `CONDITIONING` | Conditioning |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-192"></a>

### XY Inputs: NegCondList //EasyUse

Workflow ID `easy XYInputs: NegativeCondList` · Menu `EasyUse/XY Inputs`

![XY Inputs: NegCondList //EasyUse · wiring diagram](../docs-cn/art/node-192.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-193"></a>

### XY Inputs: PosCond //EasyUse

Workflow ID `easy XYInputs: PositiveCond` · Menu `EasyUse/XY Inputs`

![XY Inputs: PosCond //EasyUse · wiring diagram](../docs-cn/art/node-193.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `positive_1` | `CONDITIONING` | Conditioning |
| Optional | `positive_2` | `CONDITIONING` | Conditioning |
| Optional | `positive_3` | `CONDITIONING` | Conditioning |
| Optional | `positive_4` | `CONDITIONING` | Conditioning |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-194"></a>

### XY Inputs: PosCondList //EasyUse

Workflow ID `easy XYInputs: PositiveCondList` · Menu `EasyUse/XY Inputs`

![XY Inputs: PosCondList //EasyUse · wiring diagram](../docs-cn/art/node-194.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `CONDITIONING` | Conditioning |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-195"></a>

### XY Inputs: PromptSR //EasyUse

Workflow ID `easy XYInputs: PromptSR` · Menu `EasyUse/XY Inputs`

![XY Inputs: PromptSR //EasyUse · wiring diagram](../docs-cn/art/node-195.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `target_prompt` | `COMBO` | Dropdown |
| Required | `search_txt` | `STRING` | Text |
| Required | `replace_all_text` | `BOOLEAN` | Boolean |
| Required | `replace_count` | `INT` | 1 to 29 |
| Required | `replace_1` | `STRING` | Text |
| Required | `replace_2` | `STRING` | Text |
| Required | `replace_3` | `STRING` | Text |
| Required | `replace_4` | `STRING` | Text |
| Required | `replace_5` | `STRING` | Text |
| Required | `replace_6` | `STRING` | Text |
| Required | `replace_7` | `STRING` | Text |
| Required | `replace_8` | `STRING` | Text |
| Required | `replace_9` | `STRING` | Text |
| Required | `replace_10` | `STRING` | Text |
| Required | `replace_11` | `STRING` | Text |
| Required | `replace_12` | `STRING` | Text |
| Required | `replace_13` | `STRING` | Text |
| Required | `replace_14` | `STRING` | Text |
| Required | `replace_15` | `STRING` | Text |
| Required | `replace_16` | `STRING` | Text |
| Required | `replace_17` | `STRING` | Text |
| Required | `replace_18` | `STRING` | Text |
| Required | `replace_19` | `STRING` | Text |
| Required | `replace_20` | `STRING` | Text |
| Required | `replace_21` | `STRING` | Text |
| Required | `replace_22` | `STRING` | Text |
| Required | `replace_23` | `STRING` | Text |
| Required | `replace_24` | `STRING` | Text |
| Required | `replace_25` | `STRING` | Text |
| Required | `replace_26` | `STRING` | Text |
| Required | `replace_27` | `STRING` | Text |
| Required | `replace_28` | `STRING` | Text |
| Required | `replace_29` | `STRING` | Text |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-196"></a>

### XY Inputs: Sampler/Scheduler //EasyUse

Workflow ID `easy XYInputs: Sampler/Scheduler` · Menu `EasyUse/XY Inputs`

![XY Inputs: Sampler/Scheduler //EasyUse · wiring diagram](../docs-cn/art/node-196.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `target_parameter` | `COMBO` | Dropdown |
| Required | `input_count` | `INT` | 1 to 30 |
| Required | `sampler_1` | `COMBO` | Dropdown |
| Required | `scheduler_1` | `COMBO` | Dropdown |
| Required | `sampler_2` | `COMBO` | Dropdown |
| Required | `scheduler_2` | `COMBO` | Dropdown |
| Required | `sampler_3` | `COMBO` | Dropdown |
| Required | `scheduler_3` | `COMBO` | Dropdown |
| Required | `sampler_4` | `COMBO` | Dropdown |
| Required | `scheduler_4` | `COMBO` | Dropdown |
| Required | `sampler_5` | `COMBO` | Dropdown |
| Required | `scheduler_5` | `COMBO` | Dropdown |
| Required | `sampler_6` | `COMBO` | Dropdown |
| Required | `scheduler_6` | `COMBO` | Dropdown |
| Required | `sampler_7` | `COMBO` | Dropdown |
| Required | `scheduler_7` | `COMBO` | Dropdown |
| Required | `sampler_8` | `COMBO` | Dropdown |
| Required | `scheduler_8` | `COMBO` | Dropdown |
| Required | `sampler_9` | `COMBO` | Dropdown |
| Required | `scheduler_9` | `COMBO` | Dropdown |
| Required | `sampler_10` | `COMBO` | Dropdown |
| Required | `scheduler_10` | `COMBO` | Dropdown |
| Required | `sampler_11` | `COMBO` | Dropdown |
| Required | `scheduler_11` | `COMBO` | Dropdown |
| Required | `sampler_12` | `COMBO` | Dropdown |
| Required | `scheduler_12` | `COMBO` | Dropdown |
| Required | `sampler_13` | `COMBO` | Dropdown |
| Required | `scheduler_13` | `COMBO` | Dropdown |
| Required | `sampler_14` | `COMBO` | Dropdown |
| Required | `scheduler_14` | `COMBO` | Dropdown |
| Required | `sampler_15` | `COMBO` | Dropdown |
| Required | `scheduler_15` | `COMBO` | Dropdown |
| Required | `sampler_16` | `COMBO` | Dropdown |
| Required | `scheduler_16` | `COMBO` | Dropdown |
| Required | `sampler_17` | `COMBO` | Dropdown |
| Required | `scheduler_17` | `COMBO` | Dropdown |
| Required | `sampler_18` | `COMBO` | Dropdown |
| Required | `scheduler_18` | `COMBO` | Dropdown |
| Required | `sampler_19` | `COMBO` | Dropdown |
| Required | `scheduler_19` | `COMBO` | Dropdown |
| Required | `sampler_20` | `COMBO` | Dropdown |
| Required | `scheduler_20` | `COMBO` | Dropdown |
| Required | `sampler_21` | `COMBO` | Dropdown |
| Required | `scheduler_21` | `COMBO` | Dropdown |
| Required | `sampler_22` | `COMBO` | Dropdown |
| Required | `scheduler_22` | `COMBO` | Dropdown |
| Required | `sampler_23` | `COMBO` | Dropdown |
| Required | `scheduler_23` | `COMBO` | Dropdown |
| Required | `sampler_24` | `COMBO` | Dropdown |
| Required | `scheduler_24` | `COMBO` | Dropdown |
| Required | `sampler_25` | `COMBO` | Dropdown |
| Required | `scheduler_25` | `COMBO` | Dropdown |
| Required | `sampler_26` | `COMBO` | Dropdown |
| Required | `scheduler_26` | `COMBO` | Dropdown |
| Required | `sampler_27` | `COMBO` | Dropdown |
| Required | `scheduler_27` | `COMBO` | Dropdown |
| Required | `sampler_28` | `COMBO` | Dropdown |
| Required | `scheduler_28` | `COMBO` | Dropdown |
| Required | `sampler_29` | `COMBO` | Dropdown |
| Required | `scheduler_29` | `COMBO` | Dropdown |
| Required | `sampler_30` | `COMBO` | Dropdown |
| Required | `scheduler_30` | `COMBO` | Dropdown |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-197"></a>

### XY Inputs: Seeds++ Batch //EasyUse

Workflow ID `easy XYInputs: Seeds++ Batch` · Menu `EasyUse/XY Inputs`

![XY Inputs: Seeds++ Batch //EasyUse · wiring diagram](../docs-cn/art/node-197.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch_count` | `INT` | 1 to 50 |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-198"></a>

### XY Inputs: Steps //EasyUse

Workflow ID `easy XYInputs: Steps` · Menu `EasyUse/XY Inputs`

![XY Inputs: Steps //EasyUse · wiring diagram](../docs-cn/art/node-198.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `target_parameter` | `COMBO` | Dropdown |
| Required | `batch_count` | `INT` | 0 to 50 |
| Required | `first_step` | `INT` | 1 to 10000 |
| Required | `last_step` | `INT` | 1 to 10000 |
| Required | `first_start_step` | `INT` | 0 to 10000 |
| Required | `last_start_step` | `INT` | 0 to 10000 |
| Required | `first_end_step` | `INT` | 0 to 10000 |
| Required | `last_end_step` | `INT` | 0 to 10000 |
| Output 1 | `X or Y` | `X_Y` | — |

<a name="node-199"></a>

### If (🚫Deprecated)

Workflow ID `easy if` · Menu `EasyUse/🚫 Deprecated`

![If (🚫Deprecated) · wiring diagram](../docs-cn/art/node-199.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any` | `*` | Wildcard |
| Required | `if` | `*` | Wildcard |
| Required | `else` | `*` | Wildcard |
| Output 1 | `?` | `*` | Wildcard |

<a name="node-200"></a>

### ImageToMask (🚫Deprecated)

Workflow ID `easy imageToMask` · Menu `EasyUse/🚫 Deprecated`

![ImageToMask (🚫Deprecated) · wiring diagram](../docs-cn/art/node-200.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `channel` | `COMBO` | Dropdown |
| Output 1 | `MASK` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)
