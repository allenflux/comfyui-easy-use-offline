# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `easy imageSwitch`　·　菜单 `EasyUse/Logic/Switch`

```mermaid
flowchart LR
    N["easy imageSwitch"]
    A["image_a · IMAGE<br/>image_b · IMAGE<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_a` | `IMAGE` | 图像批次 |
| 必填 | `image_b` | `IMAGE` | 图像批次 |
| 必填 | `boolean` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-122"></a>

### easy textSwitch

工作流标识 `easy textSwitch`　·　菜单 `EasyUse/Logic/Switch`

```mermaid
flowchart LR
    N["easy textSwitch"]
    A["input · INT"] -->|必填| N
    B["text1 · STRING<br/>text2 · STRING"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `INT` | 1 ～ 2 |
| 可选 | `text1` | `STRING` | 接线输入 |
| 可选 | `text2` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-123"></a>

### easy boolean

工作流标识 `easy boolean`　·　菜单 `EasyUse/Logic/Type`

```mermaid
flowchart LR
    N["easy boolean"]
    A["value · BOOLEAN"] -->|必填| N
    N -->|输出| Z["boolean · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `BOOLEAN` | 布尔值 |
| 输出 1 | `boolean` | `BOOLEAN` | 布尔值 |

<a name="node-124"></a>

### easy float

工作流标识 `easy float`　·　菜单 `EasyUse/Logic/Type`

```mermaid
flowchart LR
    N["easy float"]
    A["value · FLOAT"] -->|必填| N
    N -->|输出| Z["float · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 浮点数 |
| 输出 1 | `float` | `FLOAT` | 浮点数 |

<a name="node-125"></a>

### easy int

工作流标识 `easy int`　·　菜单 `EasyUse/Logic/Type`

```mermaid
flowchart LR
    N["easy int"]
    A["value · INT"] -->|必填| N
    N -->|输出| Z["int · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `INT` | -999999 ～ 999999 |
| 输出 1 | `int` | `INT` | 整数 |

<a name="node-126"></a>

### easy rangeFloat

工作流标识 `easy rangeFloat`　·　菜单 `EasyUse/Logic/Type`

```mermaid
flowchart LR
    N["easy rangeFloat"]
    A["range_mode · COMBO<br/>start · FLOAT<br/>stop · FLOAT<br/>step · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["range · FLOAT<br/>range_sizes · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `range_mode` | `COMBO` | 下拉选项 |
| 必填 | `start` | `FLOAT` | -4096 ～ 4096 |
| 必填 | `stop` | `FLOAT` | -4096 ～ 4096 |
| 必填 | `step` | `FLOAT` | -4096 ～ 4096 |
| 必填 | `num_steps` | `INT` | -4096 ～ 4096 |
| 必填 | `end_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `range` | `FLOAT` | 列表 |
| 输出 2 | `range_sizes` | `INT` | 列表 |

<a name="node-127"></a>

### easy rangeInt

工作流标识 `easy rangeInt`　·　菜单 `EasyUse/Logic/Type`

```mermaid
flowchart LR
    N["easy rangeInt"]
    A["range_mode · COMBO<br/>start · INT<br/>stop · INT<br/>step · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["range · INT<br/>range_sizes · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `range_mode` | `COMBO` | 下拉选项 |
| 必填 | `start` | `INT` | -4096 ～ 4096 |
| 必填 | `stop` | `INT` | -4096 ～ 4096 |
| 必填 | `step` | `INT` | -4096 ～ 4096 |
| 必填 | `num_steps` | `INT` | -4096 ～ 4096 |
| 必填 | `end_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `range` | `INT` | 列表 |
| 输出 2 | `range_sizes` | `INT` | 列表 |

<a name="node-128"></a>

### easy string

工作流标识 `easy string`　·　菜单 `EasyUse/Logic/Type`

```mermaid
flowchart LR
    N["easy string"]
    A["value · STRING"] -->|必填| N
    N -->|输出| Z["string · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `STRING` | 文本 |
| 输出 1 | `string` | `STRING` | 文本 |

<a name="node-129"></a>

### While Loop End

工作流标识 `easy whileLoopEnd`　·　菜单 `EasyUse/Logic/While Loop`

```mermaid
flowchart LR
    N["While Loop End"]
    A["flow · FLOW_CONTROL<br/>condition · BOOLEAN"] -->|必填| N
    B["initial_value0 · *<br/>initial_value1 · *<br/>initial_value2 · *<br/>initial_value3 · *<br/>另有 16 项"] -->|可选| N
    N -->|输出| Z["value0 · *<br/>value1 · *<br/>value2 · *<br/>value3 · *<br/>另有 16 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `flow` | `FLOW_CONTROL` | — |
| 必填 | `condition` | `BOOLEAN` | 布尔值 |
| 可选 | `initial_value0` | `*` | 通配类型 |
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
| 输出 1 | `value0` | `*` | 通配类型 |
| 输出 2 | `value1` | `*` | 通配类型 |
| 输出 3 | `value2` | `*` | 通配类型 |
| 输出 4 | `value3` | `*` | 通配类型 |
| 输出 5 | `value4` | `*` | 通配类型 |
| 输出 6 | `value5` | `*` | 通配类型 |
| 输出 7 | `value6` | `*` | 通配类型 |
| 输出 8 | `value7` | `*` | 通配类型 |
| 输出 9 | `value8` | `*` | 通配类型 |
| 输出 10 | `value9` | `*` | 通配类型 |
| 输出 11 | `value10` | `*` | 通配类型 |
| 输出 12 | `value11` | `*` | 通配类型 |
| 输出 13 | `value12` | `*` | 通配类型 |
| 输出 14 | `value13` | `*` | 通配类型 |
| 输出 15 | `value14` | `*` | 通配类型 |
| 输出 16 | `value15` | `*` | 通配类型 |
| 输出 17 | `value16` | `*` | 通配类型 |
| 输出 18 | `value17` | `*` | 通配类型 |
| 输出 19 | `value18` | `*` | 通配类型 |
| 输出 20 | `value19` | `*` | 通配类型 |

<a name="node-130"></a>

### While Loop Start

工作流标识 `easy whileLoopStart`　·　菜单 `EasyUse/Logic/While Loop`

```mermaid
flowchart LR
    N["While Loop Start"]
    A["condition · BOOLEAN"] -->|必填| N
    B["initial_value0 · *<br/>initial_value1 · *<br/>initial_value2 · *<br/>initial_value3 · *<br/>另有 16 项"] -->|可选| N
    N -->|输出| Z["flow · FLOW_CONTROL<br/>value0 · *<br/>value1 · *<br/>value2 · *<br/>另有 17 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `condition` | `BOOLEAN` | 布尔值 |
| 可选 | `initial_value0` | `*` | 通配类型 |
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
| 输出 2 | `value0` | `*` | 通配类型 |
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

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)
