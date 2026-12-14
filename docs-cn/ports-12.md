# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [easy anythingIndexSwitch](#node-111) | `easy anythingIndexSwitch` | 1 / 20 | `*` |
| [easy conditioningIndexSwitch](#node-112) | `easy conditioningIndexSwitch` | 1 / 20 | `CONDITIONING` |
| [easy imageIndexSwitch](#node-113) | `easy imageIndexSwitch` | 1 / 20 | `IMAGE` |
| [easy textIndexSwitch](#node-114) | `easy textIndexSwitch` | 1 / 20 | `STRING` |
| [easy compare](#node-115) | `easy compare` | 0 / 3 | `BOOLEAN` |
| [easy mathFloat](#node-116) | `easy mathFloat` | 3 / 0 | `FLOAT` |
| [easy mathInt](#node-117) | `easy mathInt` | 3 / 0 | `INT` |
| [easy mathString](#node-118) | `easy mathString` | 4 / 0 | `BOOLEAN` |
| [easy simpleMath](#node-119) | `easy simpleMath` | 1 / 3 | `INT` · `FLOAT` · `BOOLEAN` |
| [easy simpleMathDual](#node-120) | `easy simpleMathDual` | 2 / 4 | `INT` · `FLOAT` |

<a name="node-111"></a>

### easy anythingIndexSwitch

工作流标识 `easy anythingIndexSwitch`　·　菜单 `EasyUse/Logic/Index Switch`

```mermaid
flowchart LR
    N["easy anythingIndexSwitch"]
    A["index · INT"] -->|必填| N
    B["value0 · *<br/>value1 · *<br/>value2 · *<br/>value3 · *<br/>另有 16 项"] -->|可选| N
    N -->|输出| Z["value · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `index` | `INT` | 0 ～ 9 |
| 可选 | `value0` | `*` | 通配类型 |
| 可选 | `value1` | `*` | 通配类型 |
| 可选 | `value2` | `*` | 通配类型 |
| 可选 | `value3` | `*` | 通配类型 |
| 可选 | `value4` | `*` | 通配类型 |
| 可选 | `value5` | `*` | 通配类型 |
| 可选 | `value6` | `*` | 通配类型 |
| 可选 | `value7` | `*` | 通配类型 |
| 可选 | `value8` | `*` | 通配类型 |
| 可选 | `value9` | `*` | 通配类型 |
| 可选 | `value10` | `*` | 通配类型 |
| 可选 | `value11` | `*` | 通配类型 |
| 可选 | `value12` | `*` | 通配类型 |
| 可选 | `value13` | `*` | 通配类型 |
| 可选 | `value14` | `*` | 通配类型 |
| 可选 | `value15` | `*` | 通配类型 |
| 可选 | `value16` | `*` | 通配类型 |
| 可选 | `value17` | `*` | 通配类型 |
| 可选 | `value18` | `*` | 通配类型 |
| 可选 | `value19` | `*` | 通配类型 |
| 输出 1 | `value` | `*` | 通配类型 |

<a name="node-112"></a>

### easy conditioningIndexSwitch

工作流标识 `easy conditioningIndexSwitch`　·　菜单 `EasyUse/Logic/Index Switch`

```mermaid
flowchart LR
    N["easy conditioningIndexSwitch"]
    A["index · INT"] -->|必填| N
    B["cond0 · CONDITIONING<br/>cond1 · CONDITIONING<br/>cond2 · CONDITIONING<br/>cond3 · CONDITIONING<br/>另有 16 项"] -->|可选| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `index` | `INT` | 0 ～ 9 |
| 可选 | `cond0` | `CONDITIONING` | 条件数据 |
| 可选 | `cond1` | `CONDITIONING` | 条件数据 |
| 可选 | `cond2` | `CONDITIONING` | 条件数据 |
| 可选 | `cond3` | `CONDITIONING` | 条件数据 |
| 可选 | `cond4` | `CONDITIONING` | 条件数据 |
| 可选 | `cond5` | `CONDITIONING` | 条件数据 |
| 可选 | `cond6` | `CONDITIONING` | 条件数据 |
| 可选 | `cond7` | `CONDITIONING` | 条件数据 |
| 可选 | `cond8` | `CONDITIONING` | 条件数据 |
| 可选 | `cond9` | `CONDITIONING` | 条件数据 |
| 可选 | `cond10` | `CONDITIONING` | 条件数据 |
| 可选 | `cond11` | `CONDITIONING` | 条件数据 |
| 可选 | `cond12` | `CONDITIONING` | 条件数据 |
| 可选 | `cond13` | `CONDITIONING` | 条件数据 |
| 可选 | `cond14` | `CONDITIONING` | 条件数据 |
| 可选 | `cond15` | `CONDITIONING` | 条件数据 |
| 可选 | `cond16` | `CONDITIONING` | 条件数据 |
| 可选 | `cond17` | `CONDITIONING` | 条件数据 |
| 可选 | `cond18` | `CONDITIONING` | 条件数据 |
| 可选 | `cond19` | `CONDITIONING` | 条件数据 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-113"></a>

### easy imageIndexSwitch

工作流标识 `easy imageIndexSwitch`　·　菜单 `EasyUse/Logic/Index Switch`

```mermaid
flowchart LR
    N["easy imageIndexSwitch"]
    A["index · INT"] -->|必填| N
    B["image0 · IMAGE<br/>image1 · IMAGE<br/>image2 · IMAGE<br/>image3 · IMAGE<br/>另有 16 项"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `index` | `INT` | 0 ～ 9 |
| 可选 | `image0` | `IMAGE` | 图像批次 |
| 可选 | `image1` | `IMAGE` | 图像批次 |
| 可选 | `image2` | `IMAGE` | 图像批次 |
| 可选 | `image3` | `IMAGE` | 图像批次 |
| 可选 | `image4` | `IMAGE` | 图像批次 |
| 可选 | `image5` | `IMAGE` | 图像批次 |
| 可选 | `image6` | `IMAGE` | 图像批次 |
| 可选 | `image7` | `IMAGE` | 图像批次 |
| 可选 | `image8` | `IMAGE` | 图像批次 |
| 可选 | `image9` | `IMAGE` | 图像批次 |
| 可选 | `image10` | `IMAGE` | 图像批次 |
| 可选 | `image11` | `IMAGE` | 图像批次 |
| 可选 | `image12` | `IMAGE` | 图像批次 |
| 可选 | `image13` | `IMAGE` | 图像批次 |
| 可选 | `image14` | `IMAGE` | 图像批次 |
| 可选 | `image15` | `IMAGE` | 图像批次 |
| 可选 | `image16` | `IMAGE` | 图像批次 |
| 可选 | `image17` | `IMAGE` | 图像批次 |
| 可选 | `image18` | `IMAGE` | 图像批次 |
| 可选 | `image19` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-114"></a>

### easy textIndexSwitch

工作流标识 `easy textIndexSwitch`　·　菜单 `EasyUse/Logic/Index Switch`

```mermaid
flowchart LR
    N["easy textIndexSwitch"]
    A["index · INT"] -->|必填| N
    B["text0 · STRING<br/>text1 · STRING<br/>text2 · STRING<br/>text3 · STRING<br/>另有 16 项"] -->|可选| N
    N -->|输出| Z["text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `index` | `INT` | 0 ～ 9 |
| 可选 | `text0` | `STRING` | 接线输入 |
| 可选 | `text1` | `STRING` | 接线输入 |
| 可选 | `text2` | `STRING` | 接线输入 |
| 可选 | `text3` | `STRING` | 接线输入 |
| 可选 | `text4` | `STRING` | 接线输入 |
| 可选 | `text5` | `STRING` | 接线输入 |
| 可选 | `text6` | `STRING` | 接线输入 |
| 可选 | `text7` | `STRING` | 接线输入 |
| 可选 | `text8` | `STRING` | 接线输入 |
| 可选 | `text9` | `STRING` | 接线输入 |
| 可选 | `text10` | `STRING` | 接线输入 |
| 可选 | `text11` | `STRING` | 接线输入 |
| 可选 | `text12` | `STRING` | 接线输入 |
| 可选 | `text13` | `STRING` | 接线输入 |
| 可选 | `text14` | `STRING` | 接线输入 |
| 可选 | `text15` | `STRING` | 接线输入 |
| 可选 | `text16` | `STRING` | 接线输入 |
| 可选 | `text17` | `STRING` | 接线输入 |
| 可选 | `text18` | `STRING` | 接线输入 |
| 可选 | `text19` | `STRING` | 接线输入 |
| 输出 1 | `text` | `STRING` | 文本 |

<a name="node-115"></a>

### easy compare

工作流标识 `easy compare`　·　菜单 `EasyUse/Logic/Math`

```mermaid
flowchart LR
    N["easy compare"]
    B["a · *<br/>b · *<br/>comparison · COMBO"] -->|可选| N
    N -->|输出| Z["boolean · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `a` | `*` | 通配类型 |
| 可选 | `b` | `*` | 通配类型 |
| 可选 | `comparison` | `COMBO` | 下拉选项 |
| 输出 1 | `boolean` | `BOOLEAN` | 布尔值 |

<a name="node-116"></a>

### easy mathFloat

工作流标识 `easy mathFloat`　·　菜单 `EasyUse/Logic/Math`

```mermaid
flowchart LR
    N["easy mathFloat"]
    A["a · FLOAT<br/>b · FLOAT<br/>operation · COMBO"] -->|必填| N
    N -->|输出| Z["FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `a` | `FLOAT` | 浮点数 |
| 必填 | `b` | `FLOAT` | 浮点数 |
| 必填 | `operation` | `COMBO` | 下拉选项 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-117"></a>

### easy mathInt

工作流标识 `easy mathInt`　·　菜单 `EasyUse/Logic/Math`

```mermaid
flowchart LR
    N["easy mathInt"]
    A["a · INT<br/>b · INT<br/>operation · COMBO"] -->|必填| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `a` | `INT` | 整数 |
| 必填 | `b` | `INT` | 整数 |
| 必填 | `operation` | `COMBO` | 下拉选项 |
| 输出 1 | `INT` | `INT` | 整数 |

<a name="node-118"></a>

### easy mathString

工作流标识 `easy mathString`　·　菜单 `EasyUse/Logic/Math`

```mermaid
flowchart LR
    N["easy mathString"]
    A["a · STRING<br/>b · STRING<br/>operation · COMBO<br/>case_sensitive · BOOLEAN"] -->|必填| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `a` | `STRING` | 文本 |
| 必填 | `b` | `STRING` | 文本 |
| 必填 | `operation` | `COMBO` | 下拉选项 |
| 必填 | `case_sensitive` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-119"></a>

### easy simpleMath

工作流标识 `easy simpleMath`　·　菜单 `EasyUse/Logic/Math`

```mermaid
flowchart LR
    N["easy simpleMath"]
    A["value · STRING"] -->|必填| N
    B["a · *<br/>b · *<br/>c · *"] -->|可选| N
    N -->|输出| Z["int · INT<br/>float · FLOAT<br/>boolean · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `STRING` | 文本 |
| 可选 | `a` | `*` | 通配类型 |
| 可选 | `b` | `*` | 通配类型 |
| 可选 | `c` | `*` | 通配类型 |
| 输出 1 | `int` | `INT` | 整数 |
| 输出 2 | `float` | `FLOAT` | 浮点数 |
| 输出 3 | `boolean` | `BOOLEAN` | 布尔值 |

<a name="node-120"></a>

### easy simpleMathDual

工作流标识 `easy simpleMathDual`　·　菜单 `EasyUse/Logic/Math`

```mermaid
flowchart LR
    N["easy simpleMathDual"]
    A["value1 · STRING<br/>value2 · STRING"] -->|必填| N
    B["a · *<br/>b · *<br/>c · *<br/>d · *"] -->|可选| N
    N -->|输出| Z["int1 · INT<br/>float1 · FLOAT<br/>int2 · INT<br/>float2 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value1` | `STRING` | 文本 |
| 必填 | `value2` | `STRING` | 文本 |
| 可选 | `a` | `*` | 通配类型 |
| 可选 | `b` | `*` | 通配类型 |
| 可选 | `c` | `*` | 通配类型 |
| 可选 | `d` | `*` | 通配类型 |
| 输出 1 | `int1` | `INT` | 整数 |
| 输出 2 | `float1` | `FLOAT` | 浮点数 |
| 输出 3 | `int2` | `INT` | 整数 |
| 输出 4 | `float2` | `FLOAT` | 浮点数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)
