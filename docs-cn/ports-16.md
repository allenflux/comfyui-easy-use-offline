# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [easy portraitMaster](#node-151) | `easy portraitMaster` | 40 / 0 | `STRING` |
| [easy positive](#node-152) | `easy positive` | 1 / 0 | `STRING` |
| [easy prompt](#node-153) | `easy prompt` | 8 / 0 | `STRING` |
| [easy promptAwait](#node-154) | `easy promptAwait` | 3 / 1 | `*` · `STRING` · `BOOLEAN` … |
| [easy promptConcat](#node-155) | `easy promptConcat` | 0 / 3 | `STRING` |
| [easy promptLine](#node-156) | `easy promptLine` | 4 / 0 | `STRING` · `COMBO` |
| [easy promptList](#node-157) | `easy promptList` | 5 / 1 | `LIST` · `STRING` |
| [easy promptReplace](#node-158) | `easy promptReplace` | 1 / 6 | `STRING` |
| [easy stylesSelector](#node-159) | `easy stylesSelector` | 1 / 3 | `STRING` |
| [easy wildcards](#node-160) | `easy wildcards` | 5 / 0 | `STRING` |

<a name="node-151"></a>

### easy portraitMaster

工作流标识 `easy portraitMaster`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy portraitMaster"]
    A["shot · COMBO<br/>shot_weight · FLOAT<br/>gender · COMBO<br/>age · INT<br/>另有 36 项"] -->|必填| N
    N -->|输出| Z["positive · STRING<br/>negative · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `shot` | `COMBO` | 下拉选项 |
| 必填 | `shot_weight` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `gender` | `COMBO` | 下拉选项 |
| 必填 | `age` | `INT` | 18 ～ 90 |
| 必填 | `nationality_1` | `COMBO` | 下拉选项 |
| 必填 | `nationality_2` | `COMBO` | 下拉选项 |
| 必填 | `nationality_mix` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `body_type` | `COMBO` | 下拉选项 |
| 必填 | `body_type_weight` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `model_pose` | `COMBO` | 下拉选项 |
| 必填 | `eyes_color` | `COMBO` | 下拉选项 |
| 必填 | `facial_expression` | `COMBO` | 下拉选项 |
| 必填 | `facial_expression_weight` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `face_shape` | `COMBO` | 下拉选项 |
| 必填 | `face_shape_weight` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `facial_asymmetry` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `hair_style` | `COMBO` | 下拉选项 |
| 必填 | `hair_color` | `COMBO` | 下拉选项 |
| 必填 | `disheveled` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `beard` | `COMBO` | 下拉选项 |
| 必填 | `skin_details` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `skin_pores` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `dimples` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `freckles` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `moles` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `skin_imperfections` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `skin_acne` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `tanned_skin` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `eyes_details` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `iris_details` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `circular_iris` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `circular_pupil` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `light_type` | `COMBO` | 下拉选项 |
| 必填 | `light_direction` | `COMBO` | 下拉选项 |
| 必填 | `light_weight` | `FLOAT` | 0 ～ 1.95 |
| 必填 | `photorealism_improvement` | `COMBO` | 下拉选项 |
| 必填 | `prompt_start` | `STRING` | 文本 |
| 必填 | `prompt_additional` | `STRING` | 文本 |
| 必填 | `prompt_end` | `STRING` | 文本 |
| 必填 | `negative_prompt` | `STRING` | 文本 |
| 输出 1 | `positive` | `STRING` | 文本 |
| 输出 2 | `negative` | `STRING` | 文本 |

<a name="node-152"></a>

### easy positive

工作流标识 `easy positive`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy positive"]
    A["positive · STRING"] -->|必填| N
    N -->|输出| Z["positive · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `STRING` | 文本 |
| 输出 1 | `positive` | `STRING` | 文本 |

<a name="node-153"></a>

### easy prompt

工作流标识 `easy prompt`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy prompt"]
    A["text · STRING<br/>prefix · COMBO<br/>subject · COMBO<br/>action · COMBO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["prompt · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `prefix` | `COMBO` | 下拉选项 |
| 必填 | `subject` | `COMBO` | 下拉选项 |
| 必填 | `action` | `COMBO` | 下拉选项 |
| 必填 | `clothes` | `COMBO` | 下拉选项 |
| 必填 | `environment` | `COMBO` | 下拉选项 |
| 必填 | `background` | `COMBO` | 下拉选项 |
| 必填 | `nsfw` | `COMBO` | 下拉选项 |
| 输出 1 | `prompt` | `STRING` | 文本 |

<a name="node-154"></a>

### easy promptAwait

工作流标识 `easy promptAwait`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy promptAwait"]
    A["now · *<br/>prompt · STRING<br/>toolbar · EASY_PROMPT_AWAIT_BAR"] -->|必填| N
    B["prev · *"] -->|可选| N
    N -->|输出| Z["output · *<br/>prompt · STRING<br/>continue · BOOLEAN<br/>seed · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `now` | `*` | 通配类型 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `toolbar` | `EASY_PROMPT_AWAIT_BAR` | — |
| 可选 | `prev` | `*` | 通配类型 |
| 输出 1 | `output` | `*` | 通配类型 |
| 输出 2 | `prompt` | `STRING` | 文本 |
| 输出 3 | `continue` | `BOOLEAN` | 布尔值 |
| 输出 4 | `seed` | `INT` | 整数 |

<a name="node-155"></a>

### easy promptConcat

工作流标识 `easy promptConcat`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy promptConcat"]
    B["prompt1 · STRING<br/>prompt2 · STRING<br/>separator · STRING"] -->|可选| N
    N -->|输出| Z["prompt · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `prompt1` | `STRING` | 接线输入 |
| 可选 | `prompt2` | `STRING` | 接线输入 |
| 可选 | `separator` | `STRING` | 文本 |
| 输出 1 | `prompt` | `STRING` | 文本 |

<a name="node-156"></a>

### easy promptLine

工作流标识 `easy promptLine`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy promptLine"]
    A["prompt · STRING<br/>start_index · INT<br/>max_rows · INT<br/>remove_empty_lines · BOOLEAN"] -->|必填| N
    N -->|输出| Z["STRING<br/>COMBO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `start_index` | `INT` | 0 ～ 9999 |
| 必填 | `max_rows` | `INT` | 1 ～ 9999 |
| 必填 | `remove_empty_lines` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 列表 |
| 输出 2 | `COMBO` | `COMBO` | 列表 |

<a name="node-157"></a>

### easy promptList

工作流标识 `easy promptList`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy promptList"]
    A["prompt_1 · STRING<br/>prompt_2 · STRING<br/>prompt_3 · STRING<br/>prompt_4 · STRING<br/>另有 1 项"] -->|必填| N
    B["optional_prompt_list · LIST"] -->|可选| N
    N -->|输出| Z["prompt_list · LIST<br/>prompt_strings · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt_1` | `STRING` | 文本 |
| 必填 | `prompt_2` | `STRING` | 文本 |
| 必填 | `prompt_3` | `STRING` | 文本 |
| 必填 | `prompt_4` | `STRING` | 文本 |
| 必填 | `prompt_5` | `STRING` | 文本 |
| 可选 | `optional_prompt_list` | `LIST` | — |
| 输出 1 | `prompt_list` | `LIST` | — |
| 输出 2 | `prompt_strings` | `STRING` | 列表 |

<a name="node-158"></a>

### easy promptReplace

工作流标识 `easy promptReplace`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy promptReplace"]
    A["prompt · STRING"] -->|必填| N
    B["find1 · STRING<br/>replace1 · STRING<br/>find2 · STRING<br/>replace2 · STRING<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["prompt · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 接线输入 |
| 可选 | `find1` | `STRING` | 文本 |
| 可选 | `replace1` | `STRING` | 文本 |
| 可选 | `find2` | `STRING` | 文本 |
| 可选 | `replace2` | `STRING` | 文本 |
| 可选 | `find3` | `STRING` | 文本 |
| 可选 | `replace3` | `STRING` | 文本 |
| 输出 1 | `prompt` | `STRING` | 文本 |

<a name="node-159"></a>

### easy stylesSelector

工作流标识 `easy stylesSelector`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy stylesSelector"]
    A["styles · COMBO"] -->|必填| N
    B["positive · STRING<br/>negative · STRING<br/>select_styles · EASY_PROMPT_STYLES"] -->|可选| N
    N -->|输出| Z["positive · STRING<br/>negative · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `styles` | `COMBO` | 下拉选项 |
| 可选 | `positive` | `STRING` | 接线输入 |
| 可选 | `negative` | `STRING` | 接线输入 |
| 可选 | `select_styles` | `EASY_PROMPT_STYLES` | — |
| 输出 1 | `positive` | `STRING` | 文本 |
| 输出 2 | `negative` | `STRING` | 文本 |

<a name="node-160"></a>

### easy wildcards

工作流标识 `easy wildcards`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy wildcards"]
    A["text · STRING<br/>Select to add LoRA · COMBO<br/>Select to add Wildcard · COMBO<br/>seed · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["text · STRING<br/>populated_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `Select to add LoRA` | `COMBO` | 下拉选项 |
| 必填 | `Select to add Wildcard` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `multiline_mode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `text` | `STRING` | 列表 |
| 输出 2 | `populated_text` | `STRING` | 列表 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)
