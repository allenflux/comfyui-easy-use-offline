# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [EasyLoraStack](#node-81) | `easy loraStack` | 3 / 41 | `LORA_STACK` |
| [EasyLoraSwitcher](#node-82) | `easy loraSwitcher` | 4 / 51 | `LORA_STACK` · `*` |
| [easy ab](#node-83) | `easy ab` | 2 / 0 | `*` |
| [easy anythingInversedSwitch](#node-84) | `easy anythingInversedSwitch` | 2 / 0 | `*` |
| [easy batchAnything](#node-85) | `easy batchAnything` | 2 / 0 | `*` |
| [easy blocker](#node-86) | `easy blocker` | 2 / 0 | `*` |
| [easy cleanGpuUsed](#node-87) | `easy cleanGpuUsed` | 1 / 0 | `*` |
| [easy clearCacheAll](#node-88) | `easy clearCacheAll` | 1 / 0 | `*` |
| [easy clearCacheKey](#node-89) | `easy clearCacheKey` | 2 / 0 | `*` |
| [easy convertAnything](#node-90) | `easy convertAnything` | 2 / 0 | `*` |

<a name="node-81"></a>

### EasyLoraStack

Workflow ID `easy loraStack` · Menu `EasyUse/Loaders`

![EasyLoraStack · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `toggle` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | `simple` / `advanced` |
| Required | `num_loras` | `INT` | 1 to 10 |
| Optional | `optional_lora_stack` | `LORA_STACK` | — |
| Optional | `lora_1_name` | `COMBO` | Dropdown |
| Optional | `lora_1_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_1_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_1_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_2_name` | `COMBO` | Dropdown |
| Optional | `lora_2_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_2_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_2_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_3_name` | `COMBO` | Dropdown |
| Optional | `lora_3_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_3_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_3_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_4_name` | `COMBO` | Dropdown |
| Optional | `lora_4_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_4_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_4_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_5_name` | `COMBO` | Dropdown |
| Optional | `lora_5_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_5_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_5_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_6_name` | `COMBO` | Dropdown |
| Optional | `lora_6_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_6_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_6_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_7_name` | `COMBO` | Dropdown |
| Optional | `lora_7_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_7_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_7_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_8_name` | `COMBO` | Dropdown |
| Optional | `lora_8_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_8_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_8_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_9_name` | `COMBO` | Dropdown |
| Optional | `lora_9_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_9_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_9_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_10_name` | `COMBO` | Dropdown |
| Optional | `lora_10_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_10_model_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `lora_10_clip_strength` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `lora_stack` | `LORA_STACK` | — |

<a name="node-82"></a>

### EasyLoraSwitcher

Workflow ID `easy loraSwitcher` · Menu `EasyUse/Loaders`

![EasyLoraSwitcher · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `toggle` | `BOOLEAN` | Boolean |
| Required | `select` | `INT` | 1 to 50 |
| Required | `num_loras` | `INT` | 1 to 50 |
| Required | `lora_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `optional_lora_stack` | `LORA_STACK` | — |
| Optional | `lora_1_name` | `COMBO` | Dropdown |
| Optional | `lora_2_name` | `COMBO` | Dropdown |
| Optional | `lora_3_name` | `COMBO` | Dropdown |
| Optional | `lora_4_name` | `COMBO` | Dropdown |
| Optional | `lora_5_name` | `COMBO` | Dropdown |
| Optional | `lora_6_name` | `COMBO` | Dropdown |
| Optional | `lora_7_name` | `COMBO` | Dropdown |
| Optional | `lora_8_name` | `COMBO` | Dropdown |
| Optional | `lora_9_name` | `COMBO` | Dropdown |
| Optional | `lora_10_name` | `COMBO` | Dropdown |
| Optional | `lora_11_name` | `COMBO` | Dropdown |
| Optional | `lora_12_name` | `COMBO` | Dropdown |
| Optional | `lora_13_name` | `COMBO` | Dropdown |
| Optional | `lora_14_name` | `COMBO` | Dropdown |
| Optional | `lora_15_name` | `COMBO` | Dropdown |
| Optional | `lora_16_name` | `COMBO` | Dropdown |
| Optional | `lora_17_name` | `COMBO` | Dropdown |
| Optional | `lora_18_name` | `COMBO` | Dropdown |
| Optional | `lora_19_name` | `COMBO` | Dropdown |
| Optional | `lora_20_name` | `COMBO` | Dropdown |
| Optional | `lora_21_name` | `COMBO` | Dropdown |
| Optional | `lora_22_name` | `COMBO` | Dropdown |
| Optional | `lora_23_name` | `COMBO` | Dropdown |
| Optional | `lora_24_name` | `COMBO` | Dropdown |
| Optional | `lora_25_name` | `COMBO` | Dropdown |
| Optional | `lora_26_name` | `COMBO` | Dropdown |
| Optional | `lora_27_name` | `COMBO` | Dropdown |
| Optional | `lora_28_name` | `COMBO` | Dropdown |
| Optional | `lora_29_name` | `COMBO` | Dropdown |
| Optional | `lora_30_name` | `COMBO` | Dropdown |
| Optional | `lora_31_name` | `COMBO` | Dropdown |
| Optional | `lora_32_name` | `COMBO` | Dropdown |
| Optional | `lora_33_name` | `COMBO` | Dropdown |
| Optional | `lora_34_name` | `COMBO` | Dropdown |
| Optional | `lora_35_name` | `COMBO` | Dropdown |
| Optional | `lora_36_name` | `COMBO` | Dropdown |
| Optional | `lora_37_name` | `COMBO` | Dropdown |
| Optional | `lora_38_name` | `COMBO` | Dropdown |
| Optional | `lora_39_name` | `COMBO` | Dropdown |
| Optional | `lora_40_name` | `COMBO` | Dropdown |
| Optional | `lora_41_name` | `COMBO` | Dropdown |
| Optional | `lora_42_name` | `COMBO` | Dropdown |
| Optional | `lora_43_name` | `COMBO` | Dropdown |
| Optional | `lora_44_name` | `COMBO` | Dropdown |
| Optional | `lora_45_name` | `COMBO` | Dropdown |
| Optional | `lora_46_name` | `COMBO` | Dropdown |
| Optional | `lora_47_name` | `COMBO` | Dropdown |
| Optional | `lora_48_name` | `COMBO` | Dropdown |
| Optional | `lora_49_name` | `COMBO` | Dropdown |
| Optional | `lora_50_name` | `COMBO` | Dropdown |
| Output 1 | `lora_stack` | `LORA_STACK` | — |
| Output 2 | `lora_name` | `*` | Wildcard |

<a name="node-83"></a>

### easy ab

Workflow ID `easy ab` · Menu `EasyUse/Logic`

![easy ab · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `A or B` | `BOOLEAN` | Boolean |
| Required | `in` | `*` | Wildcard |
| Output 1 | `A` | `*` | Wildcard |
| Output 2 | `B` | `*` | Wildcard |

<a name="node-84"></a>

### easy anythingInversedSwitch

Workflow ID `easy anythingInversedSwitch` · Menu `EasyUse/Logic`

![easy anythingInversedSwitch · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `index` | `INT` | 0 to 9 |
| Required | `in` | `*` | Wildcard |
| Output 1 | `out0` | `*` | Wildcard |
| Output 2 | `out1` | `*` | Wildcard |
| Output 3 | `out2` | `*` | Wildcard |
| Output 4 | `out3` | `*` | Wildcard |
| Output 5 | `out4` | `*` | Wildcard |
| Output 6 | `out5` | `*` | Wildcard |
| Output 7 | `out6` | `*` | Wildcard |
| Output 8 | `out7` | `*` | Wildcard |
| Output 9 | `out8` | `*` | Wildcard |
| Output 10 | `out9` | `*` | Wildcard |
| Output 11 | `out10` | `*` | Wildcard |
| Output 12 | `out11` | `*` | Wildcard |
| Output 13 | `out12` | `*` | Wildcard |
| Output 14 | `out13` | `*` | Wildcard |
| Output 15 | `out14` | `*` | Wildcard |
| Output 16 | `out15` | `*` | Wildcard |
| Output 17 | `out16` | `*` | Wildcard |
| Output 18 | `out17` | `*` | Wildcard |
| Output 19 | `out18` | `*` | Wildcard |
| Output 20 | `out19` | `*` | Wildcard |

<a name="node-85"></a>

### easy batchAnything

Workflow ID `easy batchAnything` · Menu `EasyUse/Logic`

![easy batchAnything · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any_1` | `*` | Wildcard |
| Required | `any_2` | `*` | Wildcard |
| Output 1 | `batch` | `*` | Wildcard |

<a name="node-86"></a>

### easy blocker

Workflow ID `easy blocker` · Menu `EasyUse/Logic`

![easy blocker · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `continue` | `BOOLEAN` | Boolean |
| Required | `in` | `*` | Wildcard |
| Output 1 | `out` | `*` | Wildcard |

<a name="node-87"></a>

### easy cleanGpuUsed

Workflow ID `easy cleanGpuUsed` · Menu `EasyUse/Logic`

![easy cleanGpuUsed · wiring diagram](../docs-cn/art/node-087.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Wildcard |
| Output 1 | `output` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-88"></a>

### easy clearCacheAll

Workflow ID `easy clearCacheAll` · Menu `EasyUse/Logic`

![easy clearCacheAll · wiring diagram](../docs-cn/art/node-088.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Wildcard |
| Output 1 | `output` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-89"></a>

### easy clearCacheKey

Workflow ID `easy clearCacheKey` · Menu `EasyUse/Logic`

![easy clearCacheKey · wiring diagram](../docs-cn/art/node-089.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Wildcard |
| Required | `cache_key` | `STRING` | Text |
| Output 1 | `output` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-90"></a>

### easy convertAnything

Workflow ID `easy convertAnything` · Menu `EasyUse/Logic`

![easy convertAnything · wiring diagram](../docs-cn/art/node-090.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `*` | `*` | Wildcard |
| Required | `output_type` | `COMBO` | Dropdown |
| Output 1 | `output` | `*` | Wildcard |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)
