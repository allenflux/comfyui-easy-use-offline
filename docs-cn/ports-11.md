# Easy Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [easy saveText](#node-101) | `easy saveText` | 5 / 1 | `STRING` · `IMAGE` |
| [easy showAnything](#node-102) | `easy showAnything` | 0 / 1 | `*` |
| [easy showTensorShape](#node-103) | `easy showTensorShape` | 1 / 0 | 执行终点 |
| [easy sleep](#node-104) | `easy sleep` | 2 / 0 | `*` |
| [easy stringJoinLines](#node-105) | `easy stringJoinLines` | 2 / 0 | `STRING` |
| [easy stringToFloatList](#node-106) | `easy stringToFloatList` | 1 / 0 | `FLOAT` |
| [easy stringToIntList](#node-107) | `easy stringToIntList` | 1 / 0 | `INT` |
| [easy xyAny](#node-108) | `easy xyAny` | 3 / 0 | `*` |
| [For Loop End](#node-109) | `easy forLoopEnd` | 1 / 19 | `*` |
| [For Loop Start](#node-110) | `easy forLoopStart` | 1 / 19 | `FLOW_CONTROL` · `INT` · `*` |

<a name="node-101"></a>

### easy saveText

工作流标识 `easy saveText`　·　菜单 `EasyUse/Logic`

![easy saveText · 接线图](art/node-101.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `output_file_path` | `STRING` | 文本 |
| 必填 | `file_name` | `STRING` | 文本 |
| 必填 | `file_extension` | `COMBO` | 下拉选项 |
| 必填 | `overwrite` | `BOOLEAN` | 布尔值 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `text` | `STRING` | 文本 |
| 输出 2 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-102"></a>

### easy showAnything

工作流标识 `easy showAnything`　·　菜单 `EasyUse/Logic`

![easy showAnything · 接线图](art/node-102.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `anything` | `*` | 通配类型 |
| 输出 1 | `output` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-103"></a>

### easy showTensorShape

工作流标识 `easy showTensorShape`　·　菜单 `EasyUse/Logic`

![easy showTensorShape · 接线图](art/node-103.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tensor` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-104"></a>

### easy sleep

工作流标识 `easy sleep`　·　菜单 `EasyUse/Logic`

![easy sleep · 接线图](art/node-104.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 必填 | `delay` | `FLOAT` | 0.0 ～ 1000000 |
| 输出 1 | `out` | `*` | 通配类型 |

<a name="node-105"></a>

### easy stringJoinLines

工作流标识 `easy stringJoinLines`　·　菜单 `EasyUse/Logic`

![easy stringJoinLines · 接线图](art/node-105.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 必填 | `delimiter` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-106"></a>

### easy stringToFloatList

工作流标识 `easy stringToFloatList`　·　菜单 `EasyUse/Logic`

![easy stringToFloatList · 接线图](art/node-106.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-107"></a>

### easy stringToIntList

工作流标识 `easy stringToIntList`　·　菜单 `EasyUse/Logic`

![easy stringToIntList · 接线图](art/node-107.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 输出 1 | `INT` | `INT` | 整数 |

<a name="node-108"></a>

### easy xyAny

工作流标识 `easy xyAny`　·　菜单 `EasyUse/Logic`

![easy xyAny · 接线图](art/node-108.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `X` | `*` | 通配类型 |
| 必填 | `Y` | `*` | 通配类型 |
| 必填 | `direction` | `COMBO` | 下拉选项 |
| 输出 1 | `X` | `*` | 列表 |
| 输出 2 | `Y` | `*` | 列表 |

<a name="node-109"></a>

### For Loop End

工作流标识 `easy forLoopEnd`　·　菜单 `EasyUse/Logic/For Loop`

![For Loop End · 接线图](art/node-109.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `flow` | `FLOW_CONTROL` | — |
| 可选 | `initial_value1` | `*` | 通配类型 |
| 可选 | `initial_value2` | `*` | 通配类型 |
| 可选 | `initial_value3` | `*` | 通配类型 |
| 可选 | `initial_value4` | `*` | 通配类型 |
| 可选 | `initial_value5` | `*` | 通配类型 |
| 可选 | `initial_value6` | `*` | 通配类型 |
| 可选 | `initial_value7` | `*` | 通配类型 |
| 可选 | `initial_value8` | `*` | 通配类型 |
| 可选 | `initial_value9` | `*` | 通配类型 |
| 可选 | `initial_value10` | `*` | 通配类型 |
| 可选 | `initial_value11` | `*` | 通配类型 |
| 可选 | `initial_value12` | `*` | 通配类型 |
| 可选 | `initial_value13` | `*` | 通配类型 |
| 可选 | `initial_value14` | `*` | 通配类型 |
| 可选 | `initial_value15` | `*` | 通配类型 |
| 可选 | `initial_value16` | `*` | 通配类型 |
| 可选 | `initial_value17` | `*` | 通配类型 |
| 可选 | `initial_value18` | `*` | 通配类型 |
| 可选 | `initial_value19` | `*` | 通配类型 |
| 输出 1 | `value1` | `*` | 通配类型 |
| 输出 2 | `value2` | `*` | 通配类型 |
| 输出 3 | `value3` | `*` | 通配类型 |
| 输出 4 | `value4` | `*` | 通配类型 |
| 输出 5 | `value5` | `*` | 通配类型 |
| 输出 6 | `value6` | `*` | 通配类型 |
| 输出 7 | `value7` | `*` | 通配类型 |
| 输出 8 | `value8` | `*` | 通配类型 |
| 输出 9 | `value9` | `*` | 通配类型 |
| 输出 10 | `value10` | `*` | 通配类型 |
| 输出 11 | `value11` | `*` | 通配类型 |
| 输出 12 | `value12` | `*` | 通配类型 |
| 输出 13 | `value13` | `*` | 通配类型 |
| 输出 14 | `value14` | `*` | 通配类型 |
| 输出 15 | `value15` | `*` | 通配类型 |
| 输出 16 | `value16` | `*` | 通配类型 |
| 输出 17 | `value17` | `*` | 通配类型 |
| 输出 18 | `value18` | `*` | 通配类型 |
| 输出 19 | `value19` | `*` | 通配类型 |

<a name="node-110"></a>

### For Loop Start

工作流标识 `easy forLoopStart`　·　菜单 `EasyUse/Logic/For Loop`

![For Loop Start · 接线图](art/node-110.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `total` | `INT` | 0 ～ 100000 |
| 可选 | `initial_value1` | `*` | 通配类型 |
| 可选 | `initial_value2` | `*` | 通配类型 |
| 可选 | `initial_value3` | `*` | 通配类型 |
| 可选 | `initial_value4` | `*` | 通配类型 |
| 可选 | `initial_value5` | `*` | 通配类型 |
| 可选 | `initial_value6` | `*` | 通配类型 |
| 可选 | `initial_value7` | `*` | 通配类型 |
| 可选 | `initial_value8` | `*` | 通配类型 |
| 可选 | `initial_value9` | `*` | 通配类型 |
| 可选 | `initial_value10` | `*` | 通配类型 |
| 可选 | `initial_value11` | `*` | 通配类型 |
| 可选 | `initial_value12` | `*` | 通配类型 |
| 可选 | `initial_value13` | `*` | 通配类型 |
| 可选 | `initial_value14` | `*` | 通配类型 |
| 可选 | `initial_value15` | `*` | 通配类型 |
| 可选 | `initial_value16` | `*` | 通配类型 |
| 可选 | `initial_value17` | `*` | 通配类型 |
| 可选 | `initial_value18` | `*` | 通配类型 |
| 可选 | `initial_value19` | `*` | 通配类型 |
| 输出 1 | `flow` | `FLOW_CONTROL` | — |
| 输出 2 | `index` | `INT` | 整数 |
| 输出 3 | `value1` | `*` | 通配类型 |
| 输出 4 | `value2` | `*` | 通配类型 |
| 输出 5 | `value3` | `*` | 通配类型 |
| 输出 6 | `value4` | `*` | 通配类型 |
| 输出 7 | `value5` | `*` | 通配类型 |
| 输出 8 | `value6` | `*` | 通配类型 |
| 输出 9 | `value7` | `*` | 通配类型 |
| 输出 10 | `value8` | `*` | 通配类型 |
| 输出 11 | `value9` | `*` | 通配类型 |
| 输出 12 | `value10` | `*` | 通配类型 |
| 输出 13 | `value11` | `*` | 通配类型 |
| 输出 14 | `value12` | `*` | 通配类型 |
| 输出 15 | `value13` | `*` | 通配类型 |
| 输出 16 | `value14` | `*` | 通配类型 |
| 输出 17 | `value15` | `*` | 通配类型 |
| 输出 18 | `value16` | `*` | 通配类型 |
| 输出 19 | `value17` | `*` | 通配类型 |
| 输出 20 | `value18` | `*` | 通配类型 |
| 输出 21 | `value19` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)
