# Easy Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `easy ifElse`　·　菜单 `EasyUse/Logic`

![easy ifElse · 接线图](art/node-091.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean` | `BOOLEAN` | 布尔值 |
| 必填 | `on_true` | `*` | 通配类型 |
| 必填 | `on_false` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-92"></a>

### easy indexAnything

工作流标识 `easy indexAnything`　·　菜单 `EasyUse/Logic`

![easy indexAnything · 接线图](art/node-092.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 必填 | `index` | `INT` | -1000000 ～ 1000000 |
| 输出 1 | `out` | `*` | 通配类型 |

<a name="node-93"></a>

### easy isFileExist

工作流标识 `easy isFileExist`　·　菜单 `EasyUse/Logic`

![easy isFileExist · 接线图](art/node-093.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `file_path` | `STRING` | 文本 |
| 必填 | `file_name` | `STRING` | 文本 |
| 必填 | `file_extension` | `STRING` | 文本 |
| 输出 1 | `boolean` | `BOOLEAN` | 布尔值 |

<a name="node-94"></a>

### easy isMaskEmpty

工作流标识 `easy isMaskEmpty`　·　菜单 `EasyUse/Logic`

![easy isMaskEmpty · 接线图](art/node-094.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `boolean` | `BOOLEAN` | 布尔值 |

<a name="node-95"></a>

### easy isNone

工作流标识 `easy isNone`　·　菜单 `EasyUse/Logic`

![easy isNone · 接线图](art/node-095.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 输出 1 | `boolean` | `BOOLEAN` | 布尔值 |

<a name="node-96"></a>

### easy isSDXL

工作流标识 `easy isSDXL`　·　菜单 `EasyUse/Logic`

![easy isSDXL · 接线图](art/node-096.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `optional_pipe` | `PIPE_LINE` | — |
| 可选 | `optional_clip` | `CLIP` | 文本编码器 |
| 输出 1 | `boolean` | `BOOLEAN` | 布尔值 |

<a name="node-97"></a>

### easy lengthAnything

工作流标识 `easy lengthAnything`　·　菜单 `EasyUse/Logic`

![easy lengthAnything · 接线图](art/node-097.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 输出 1 | `length` | `INT` | 整数 |

<a name="node-98"></a>

### easy outputToList

工作流标识 `easy outputToList`　·　菜单 `EasyUse/Logic`

![easy outputToList · 接线图](art/node-098.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tuple` | `*` | 通配类型 |
| 输出 1 | `list` | `*` | 列表 |

<a name="node-99"></a>

### easy PassOrNone

工作流标识 `easy PassOrNone`　·　菜单 `EasyUse/Logic`

![easy PassOrNone · 接线图](art/node-099.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `anything` | `*` | 通配类型 |
| 可选 | `default` | `*` | 通配类型 |
| 输出 1 | `output` | `*` | 通配类型 |
| 输出 2 | `is_none` | `BOOLEAN` | 布尔值 |

<a name="node-100"></a>

### easy pixels

工作流标识 `easy pixels`　·　菜单 `EasyUse/Logic`

![easy pixels · 接线图](art/node-100.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `width` | `INT` | 64 ～ 16384 |
| 必填 | `height` | `INT` | 64 ～ 16384 |
| 必填 | `scale` | `FLOAT` | 0.001 ～ 10 |
| 必填 | `flip_w/h` | `BOOLEAN` | 布尔值 |
| 输出 1 | `width_norm` | `INT` | 整数 |
| 输出 2 | `height_norm` | `INT` | 整数 |
| 输出 3 | `width` | `*` | 通配类型 |
| 输出 4 | `height` | `*` | 通配类型 |
| 输出 5 | `scale_factor` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)
