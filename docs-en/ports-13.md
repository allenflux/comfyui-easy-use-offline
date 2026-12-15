# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy imageSwitch](#node-121) | `easy imageSwitch` | 3 / 0 | `IMAGE` |
| [easy textSwitch](#node-122) | `easy textSwitch` | 1 / 2 | `STRING` |
| [easy boolean](#node-123) | `easy boolean` | 1 / 0 | `BOOLEAN` |
| [easy float](#node-124) | `easy float` | 1 / 0 | `FLOAT` |
| [easy int](#node-125) | `easy int` | 1 / 0 | `INT` |
| [easy rangeFloat](#node-126) | `easy rangeFloat` | 6 / 0 | `FLOAT` · `INT` |
| [easy rangeInt](#node-127) | `easy rangeInt` | 6 / 0 | `INT` |
| [easy string](#node-128) | `easy string` | 1 / 0 | `STRING` |
| [While Loop End](#node-129) | `easy whileLoopEnd` | 2 / 20 | `*` |
| [While Loop Start](#node-130) | `easy whileLoopStart` | 1 / 20 | `FLOW_CONTROL` · `*` |

<a name="node-121"></a>

### easy imageSwitch

Workflow ID `easy imageSwitch` · Menu `EasyUse/Logic/Switch`

![easy imageSwitch · wiring diagram](../docs-cn/art/node-121.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_a` | `IMAGE` | Image batch |
| Required | `image_b` | `IMAGE` | Image batch |
| Required | `boolean` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-122"></a>

### easy textSwitch

Workflow ID `easy textSwitch` · Menu `EasyUse/Logic/Switch`

![easy textSwitch · wiring diagram](../docs-cn/art/node-122.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `INT` | 1 to 2 |
| Optional | `text1` | `STRING` | Connected input |
| Optional | `text2` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-123"></a>

### easy boolean

Workflow ID `easy boolean` · Menu `EasyUse/Logic/Type`

![easy boolean · wiring diagram](../docs-cn/art/node-123.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `BOOLEAN` | Boolean |
| Output 1 | `boolean` | `BOOLEAN` | Boolean |

<a name="node-124"></a>

### easy float

Workflow ID `easy float` · Menu `EasyUse/Logic/Type`

![easy float · wiring diagram](../docs-cn/art/node-124.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | Float |
| Output 1 | `float` | `FLOAT` | Float |

<a name="node-125"></a>

### easy int

Workflow ID `easy int` · Menu `EasyUse/Logic/Type`

![easy int · wiring diagram](../docs-cn/art/node-125.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `INT` | -999999 to 999999 |
| Output 1 | `int` | `INT` | Integer |

<a name="node-126"></a>

### easy rangeFloat

Workflow ID `easy rangeFloat` · Menu `EasyUse/Logic/Type`

![easy rangeFloat · wiring diagram](../docs-cn/art/node-126.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `range_mode` | `COMBO` | Dropdown |
| Required | `start` | `FLOAT` | -4096 to 4096 |
| Required | `stop` | `FLOAT` | -4096 to 4096 |
| Required | `step` | `FLOAT` | -4096 to 4096 |
| Required | `num_steps` | `INT` | -4096 to 4096 |
| Required | `end_mode` | `COMBO` | Dropdown |
| Output 1 | `range` | `FLOAT` | List |
| Output 2 | `range_sizes` | `INT` | List |

<a name="node-127"></a>

### easy rangeInt

Workflow ID `easy rangeInt` · Menu `EasyUse/Logic/Type`

![easy rangeInt · wiring diagram](../docs-cn/art/node-127.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `range_mode` | `COMBO` | Dropdown |
| Required | `start` | `INT` | -4096 to 4096 |
| Required | `stop` | `INT` | -4096 to 4096 |
| Required | `step` | `INT` | -4096 to 4096 |
| Required | `num_steps` | `INT` | -4096 to 4096 |
| Required | `end_mode` | `COMBO` | Dropdown |
| Output 1 | `range` | `INT` | List |
| Output 2 | `range_sizes` | `INT` | List |

<a name="node-128"></a>

### easy string

Workflow ID `easy string` · Menu `EasyUse/Logic/Type`

![easy string · wiring diagram](../docs-cn/art/node-128.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `STRING` | Text |
| Output 1 | `string` | `STRING` | Text |

<a name="node-129"></a>

### While Loop End

Workflow ID `easy whileLoopEnd` · Menu `EasyUse/Logic/While Loop`

![While Loop End · wiring diagram](../docs-cn/art/node-129.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `flow` | `FLOW_CONTROL` | — |
| Required | `condition` | `BOOLEAN` | Boolean |
| Optional | `initial_value0` | `*` | Wildcard |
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
| Output 1 | `value0` | `*` | Wildcard |
| Output 2 | `value1` | `*` | Wildcard |
| Output 3 | `value2` | `*` | Wildcard |
| Output 4 | `value3` | `*` | Wildcard |
| Output 5 | `value4` | `*` | Wildcard |
| Output 6 | `value5` | `*` | Wildcard |
| Output 7 | `value6` | `*` | Wildcard |
| Output 8 | `value7` | `*` | Wildcard |
| Output 9 | `value8` | `*` | Wildcard |
| Output 10 | `value9` | `*` | Wildcard |
| Output 11 | `value10` | `*` | Wildcard |
| Output 12 | `value11` | `*` | Wildcard |
| Output 13 | `value12` | `*` | Wildcard |
| Output 14 | `value13` | `*` | Wildcard |
| Output 15 | `value14` | `*` | Wildcard |
| Output 16 | `value15` | `*` | Wildcard |
| Output 17 | `value16` | `*` | Wildcard |
| Output 18 | `value17` | `*` | Wildcard |
| Output 19 | `value18` | `*` | Wildcard |
| Output 20 | `value19` | `*` | Wildcard |

<a name="node-130"></a>

### While Loop Start

Workflow ID `easy whileLoopStart` · Menu `EasyUse/Logic/While Loop`

![While Loop Start · wiring diagram](../docs-cn/art/node-130.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `condition` | `BOOLEAN` | Boolean |
| Optional | `initial_value0` | `*` | Wildcard |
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
| Output 2 | `value0` | `*` | Wildcard |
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

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)
