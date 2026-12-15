# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy ifElse](#node-91) | `easy ifElse` | 3 / 0 | `*` |
| [easy indexAnything](#node-92) | `easy indexAnything` | 2 / 0 | `*` |
| [easy isFileExist](#node-93) | `easy isFileExist` | 3 / 0 | `BOOLEAN` |
| [easy isMaskEmpty](#node-94) | `easy isMaskEmpty` | 1 / 0 | `BOOLEAN` |
| [easy isNone](#node-95) | `easy isNone` | 1 / 0 | `BOOLEAN` |
| [easy isSDXL](#node-96) | `easy isSDXL` | 0 / 2 | `BOOLEAN` |
| [easy lengthAnything](#node-97) | `easy lengthAnything` | 1 / 0 | `INT` |
| [easy outputToList](#node-98) | `easy outputToList` | 1 / 0 | `*` |
| [easy PassOrNone](#node-99) | `easy PassOrNone` | 0 / 2 | `*` · `BOOLEAN` |
| [easy pixels](#node-100) | `easy pixels` | 5 / 0 | `INT` · `*` |

<a name="node-91"></a>

### easy ifElse

Workflow ID `easy ifElse` · Menu `EasyUse/Logic`

![easy ifElse · wiring diagram](../docs-cn/art/node-091.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `boolean` | `BOOLEAN` | Boolean |
| Required | `on_true` | `*` | Wildcard |
| Required | `on_false` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-92"></a>

### easy indexAnything

Workflow ID `easy indexAnything` · Menu `EasyUse/Logic`

![easy indexAnything · wiring diagram](../docs-cn/art/node-092.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any` | `*` | Wildcard |
| Required | `index` | `INT` | -1000000 to 1000000 |
| Output 1 | `out` | `*` | Wildcard |

<a name="node-93"></a>

### easy isFileExist

Workflow ID `easy isFileExist` · Menu `EasyUse/Logic`

![easy isFileExist · wiring diagram](../docs-cn/art/node-093.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `file_path` | `STRING` | Text |
| Required | `file_name` | `STRING` | Text |
| Required | `file_extension` | `STRING` | Text |
| Output 1 | `boolean` | `BOOLEAN` | Boolean |

<a name="node-94"></a>

### easy isMaskEmpty

Workflow ID `easy isMaskEmpty` · Menu `EasyUse/Logic`

![easy isMaskEmpty · wiring diagram](../docs-cn/art/node-094.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Output 1 | `boolean` | `BOOLEAN` | Boolean |

<a name="node-95"></a>

### easy isNone

Workflow ID `easy isNone` · Menu `EasyUse/Logic`

![easy isNone · wiring diagram](../docs-cn/art/node-095.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any` | `*` | Wildcard |
| Output 1 | `boolean` | `BOOLEAN` | Boolean |

<a name="node-96"></a>

### easy isSDXL

Workflow ID `easy isSDXL` · Menu `EasyUse/Logic`

![easy isSDXL · wiring diagram](../docs-cn/art/node-096.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `optional_pipe` | `PIPE_LINE` | — |
| Optional | `optional_clip` | `CLIP` | Text encoder |
| Output 1 | `boolean` | `BOOLEAN` | Boolean |

<a name="node-97"></a>

### easy lengthAnything

Workflow ID `easy lengthAnything` · Menu `EasyUse/Logic`

![easy lengthAnything · wiring diagram](../docs-cn/art/node-097.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any` | `*` | Wildcard |
| Output 1 | `length` | `INT` | Integer |

<a name="node-98"></a>

### easy outputToList

Workflow ID `easy outputToList` · Menu `EasyUse/Logic`

![easy outputToList · wiring diagram](../docs-cn/art/node-098.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tuple` | `*` | Wildcard |
| Output 1 | `list` | `*` | List |

<a name="node-99"></a>

### easy PassOrNone

Workflow ID `easy PassOrNone` · Menu `EasyUse/Logic`

![easy PassOrNone · wiring diagram](../docs-cn/art/node-099.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `anything` | `*` | Wildcard |
| Optional | `default` | `*` | Wildcard |
| Output 1 | `output` | `*` | Wildcard |
| Output 2 | `is_none` | `BOOLEAN` | Boolean |

<a name="node-100"></a>

### easy pixels

Workflow ID `easy pixels` · Menu `EasyUse/Logic`

![easy pixels · wiring diagram](../docs-cn/art/node-100.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `width` | `INT` | 64 to 16384 |
| Required | `height` | `INT` | 64 to 16384 |
| Required | `scale` | `FLOAT` | 0.001 to 10 |
| Required | `flip_w/h` | `BOOLEAN` | Boolean |
| Output 1 | `width_norm` | `INT` | Integer |
| Output 2 | `height_norm` | `INT` | Integer |
| Output 3 | `width` | `*` | Wildcard |
| Output 4 | `height` | `*` | Wildcard |
| Output 5 | `scale_factor` | `*` | Wildcard |

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)
