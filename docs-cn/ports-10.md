# ComfyUI-Easy-Use · 接线图册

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

```mermaid
flowchart LR
    N["easy ifElse"]
    A["boolean · BOOLEAN<br/>on_true · *<br/>on_false · *"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean` | `BOOLEAN` | 布尔值 |
| 必填 | `on_true` | `*` | 通配类型 |
| 必填 | `on_false` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-92"></a>

### easy indexAnything

工作流标识 `easy indexAnything`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy indexAnything"]
    A["any · *<br/>index · INT"] -->|必填| N
    N -->|输出| Z["out · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 必填 | `index` | `INT` | -1000000 ～ 1000000 |
| 输出 1 | `out` | `*` | 通配类型 |

<a name="node-93"></a>

### easy isFileExist

工作流标识 `easy isFileExist`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy isFileExist"]
    A["file_path · STRING<br/>file_name · STRING<br/>file_extension · STRING"] -->|必填| N
    N -->|输出| Z["boolean · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `file_path` | `STRING` | 文本 |
| 必填 | `file_name` | `STRING` | 文本 |
| 必填 | `file_extension` | `STRING` | 文本 |
| 输出 1 | `boolean` | `BOOLEAN` | 布尔值 |

<a name="node-94"></a>

### easy isMaskEmpty

工作流标识 `easy isMaskEmpty`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy isMaskEmpty"]
    A["mask · MASK"] -->|必填| N
    N -->|输出| Z["boolean · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `boolean` | `BOOLEAN` | 布尔值 |

<a name="node-95"></a>

### easy isNone

工作流标识 `easy isNone`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy isNone"]
    A["any · *"] -->|必填| N
    N -->|输出| Z["boolean · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 输出 1 | `boolean` | `BOOLEAN` | 布尔值 |

<a name="node-96"></a>

### easy isSDXL

工作流标识 `easy isSDXL`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy isSDXL"]
    B["optional_pipe · PIPE_LINE<br/>optional_clip · CLIP"] -->|可选| N
    N -->|输出| Z["boolean · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `optional_pipe` | `PIPE_LINE` | — |
| 可选 | `optional_clip` | `CLIP` | 文本编码器 |
| 输出 1 | `boolean` | `BOOLEAN` | 布尔值 |

<a name="node-97"></a>

### easy lengthAnything

工作流标识 `easy lengthAnything`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy lengthAnything"]
    A["any · *"] -->|必填| N
    N -->|输出| Z["length · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 输出 1 | `length` | `INT` | 整数 |

<a name="node-98"></a>

### easy outputToList

工作流标识 `easy outputToList`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy outputToList"]
    A["tuple · *"] -->|必填| N
    N -->|输出| Z["list · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tuple` | `*` | 通配类型 |
| 输出 1 | `list` | `*` | 列表 |

<a name="node-99"></a>

### easy PassOrNone

工作流标识 `easy PassOrNone`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy PassOrNone"]
    B["anything · *<br/>default · *"] -->|可选| N
    N -->|输出| Z["output · *<br/>is_none · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `anything` | `*` | 通配类型 |
| 可选 | `default` | `*` | 通配类型 |
| 输出 1 | `output` | `*` | 通配类型 |
| 输出 2 | `is_none` | `BOOLEAN` | 布尔值 |

<a name="node-100"></a>

### easy pixels

工作流标识 `easy pixels`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy pixels"]
    A["resolution · COMBO<br/>width · INT<br/>height · INT<br/>scale · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["width_norm · INT<br/>height_norm · INT<br/>width · *<br/>height · *<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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
