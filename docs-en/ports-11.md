# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy saveText](#node-101) | `easy saveText` | 5 / 1 | `STRING` · `IMAGE` |
| [easy showAnything](#node-102) | `easy showAnything` | 0 / 1 | `*` |
| [easy showTensorShape](#node-103) | `easy showTensorShape` | 1 / 0 | Output node |
| [easy sleep](#node-104) | `easy sleep` | 2 / 0 | `*` |
| [easy stringJoinLines](#node-105) | `easy stringJoinLines` | 2 / 0 | `STRING` |
| [easy stringToFloatList](#node-106) | `easy stringToFloatList` | 1 / 0 | `FLOAT` |
| [easy stringToIntList](#node-107) | `easy stringToIntList` | 1 / 0 | `INT` |
| [easy xyAny](#node-108) | `easy xyAny` | 3 / 0 | `*` |
| [For Loop End](#node-109) | `easy forLoopEnd` | 1 / 19 | `*` |
| [For Loop Start](#node-110) | `easy forLoopStart` | 1 / 19 | `FLOW_CONTROL` · `INT` · `*` |

<a name="node-101"></a>

### easy saveText

Workflow ID `easy saveText` · Menu `EasyUse/Logic`

![easy saveText · wiring diagram](../docs-cn/art/node-101.svg)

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

<a name="node-102"></a>

### easy showAnything

Workflow ID `easy showAnything` · Menu `EasyUse/Logic`

![easy showAnything · wiring diagram](../docs-cn/art/node-102.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `anything` | `*` | Wildcard |
| Output 1 | `output` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-103"></a>

### easy showTensorShape

Workflow ID `easy showTensorShape` · Menu `EasyUse/Logic`

![easy showTensorShape · wiring diagram](../docs-cn/art/node-103.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tensor` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-104"></a>

### easy sleep

Workflow ID `easy sleep` · Menu `EasyUse/Logic`

![easy sleep · wiring diagram](../docs-cn/art/node-104.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any` | `*` | Wildcard |
| Required | `delay` | `FLOAT` | 0.0 to 1000000 |
| Output 1 | `out` | `*` | Wildcard |

<a name="node-105"></a>

### easy stringJoinLines

Workflow ID `easy stringJoinLines` · Menu `EasyUse/Logic`

![easy stringJoinLines · wiring diagram](../docs-cn/art/node-105.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Text |
| Required | `delimiter` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-106"></a>

### easy stringToFloatList

Workflow ID `easy stringToFloatList` · Menu `EasyUse/Logic`

![easy stringToFloatList · wiring diagram](../docs-cn/art/node-106.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Text |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-107"></a>

### easy stringToIntList

Workflow ID `easy stringToIntList` · Menu `EasyUse/Logic`

![easy stringToIntList · wiring diagram](../docs-cn/art/node-107.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Text |
| Output 1 | `INT` | `INT` | Integer |

<a name="node-108"></a>

### easy xyAny

Workflow ID `easy xyAny` · Menu `EasyUse/Logic`

![easy xyAny · wiring diagram](../docs-cn/art/node-108.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `X` | `*` | Wildcard |
| Required | `Y` | `*` | Wildcard |
| Required | `direction` | `COMBO` | Dropdown |
| Output 1 | `X` | `*` | List |
| Output 2 | `Y` | `*` | List |

<a name="node-109"></a>

### For Loop End

Workflow ID `easy forLoopEnd` · Menu `EasyUse/Logic/For Loop`

![For Loop End · wiring diagram](../docs-cn/art/node-109.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `flow` | `FLOW_CONTROL` | — |
| Optional | `initial_value1` | `*` | Wildcard |
| Optional | `initial_value2` | `*` | Wildcard |
| Optional | `initial_value3` | `*` | Wildcard |
| Optional | `initial_value4` | `*` | Wildcard |
| Optional | `initial_value5` | `*` | Wildcard |
| Optional | `initial_value6` | `*` | Wildcard |
| Optional | `initial_value7` | `*` | Wildcard |
| Optional | `initial_value8` | `*` | Wildcard |
| Optional | `initial_value9` | `*` | Wildcard |
| Optional | `initial_value10` | `*` | Wildcard |
| Optional | `initial_value11` | `*` | Wildcard |
| Optional | `initial_value12` | `*` | Wildcard |
| Optional | `initial_value13` | `*` | Wildcard |
| Optional | `initial_value14` | `*` | Wildcard |
| Optional | `initial_value15` | `*` | Wildcard |
| Optional | `initial_value16` | `*` | Wildcard |
| Optional | `initial_value17` | `*` | Wildcard |
| Optional | `initial_value18` | `*` | Wildcard |
| Optional | `initial_value19` | `*` | Wildcard |
| Output 1 | `value1` | `*` | Wildcard |
| Output 2 | `value2` | `*` | Wildcard |
| Output 3 | `value3` | `*` | Wildcard |
| Output 4 | `value4` | `*` | Wildcard |
| Output 5 | `value5` | `*` | Wildcard |
| Output 6 | `value6` | `*` | Wildcard |
| Output 7 | `value7` | `*` | Wildcard |
| Output 8 | `value8` | `*` | Wildcard |
| Output 9 | `value9` | `*` | Wildcard |
| Output 10 | `value10` | `*` | Wildcard |
| Output 11 | `value11` | `*` | Wildcard |
| Output 12 | `value12` | `*` | Wildcard |
| Output 13 | `value13` | `*` | Wildcard |
| Output 14 | `value14` | `*` | Wildcard |
| Output 15 | `value15` | `*` | Wildcard |
| Output 16 | `value16` | `*` | Wildcard |
| Output 17 | `value17` | `*` | Wildcard |
| Output 18 | `value18` | `*` | Wildcard |
| Output 19 | `value19` | `*` | Wildcard |

<a name="node-110"></a>

### For Loop Start

Workflow ID `easy forLoopStart` · Menu `EasyUse/Logic/For Loop`

![For Loop Start · wiring diagram](../docs-cn/art/node-110.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `total` | `INT` | 0 to 100000 |
| Optional | `initial_value1` | `*` | Wildcard |
| Optional | `initial_value2` | `*` | Wildcard |
| Optional | `initial_value3` | `*` | Wildcard |
| Optional | `initial_value4` | `*` | Wildcard |
| Optional | `initial_value5` | `*` | Wildcard |
| Optional | `initial_value6` | `*` | Wildcard |
| Optional | `initial_value7` | `*` | Wildcard |
| Optional | `initial_value8` | `*` | Wildcard |
| Optional | `initial_value9` | `*` | Wildcard |
| Optional | `initial_value10` | `*` | Wildcard |
| Optional | `initial_value11` | `*` | Wildcard |
| Optional | `initial_value12` | `*` | Wildcard |
| Optional | `initial_value13` | `*` | Wildcard |
| Optional | `initial_value14` | `*` | Wildcard |
| Optional | `initial_value15` | `*` | Wildcard |
| Optional | `initial_value16` | `*` | Wildcard |
| Optional | `initial_value17` | `*` | Wildcard |
| Optional | `initial_value18` | `*` | Wildcard |
| Optional | `initial_value19` | `*` | Wildcard |
| Output 1 | `flow` | `FLOW_CONTROL` | — |
| Output 2 | `index` | `INT` | Integer |
| Output 3 | `value1` | `*` | Wildcard |
| Output 4 | `value2` | `*` | Wildcard |
| Output 5 | `value3` | `*` | Wildcard |
| Output 6 | `value4` | `*` | Wildcard |
| Output 7 | `value5` | `*` | Wildcard |
| Output 8 | `value6` | `*` | Wildcard |
| Output 9 | `value7` | `*` | Wildcard |
| Output 10 | `value8` | `*` | Wildcard |
| Output 11 | `value9` | `*` | Wildcard |
| Output 12 | `value10` | `*` | Wildcard |
| Output 13 | `value11` | `*` | Wildcard |
| Output 14 | `value12` | `*` | Wildcard |
| Output 15 | `value13` | `*` | Wildcard |
| Output 16 | `value14` | `*` | Wildcard |
| Output 17 | `value15` | `*` | Wildcard |
| Output 18 | `value16` | `*` | Wildcard |
| Output 19 | `value17` | `*` | Wildcard |
| Output 20 | `value18` | `*` | Wildcard |
| Output 21 | `value19` | `*` | Wildcard |

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)
