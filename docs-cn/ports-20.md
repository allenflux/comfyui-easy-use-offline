# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [XY Inputs: NegCond //EasyUse](#node-191) | `easy XYInputs: NegativeCond` | 0 / 4 | `X_Y` |
| [XY Inputs: NegCondList //EasyUse](#node-192) | `easy XYInputs: NegativeCondList` | 1 / 0 | `X_Y` |
| [XY Inputs: PosCond //EasyUse](#node-193) | `easy XYInputs: PositiveCond` | 0 / 4 | `X_Y` |
| [XY Inputs: PosCondList //EasyUse](#node-194) | `easy XYInputs: PositiveCondList` | 1 / 0 | `X_Y` |
| [XY Inputs: PromptSR //EasyUse](#node-195) | `easy XYInputs: PromptSR` | 33 / 0 | `X_Y` |
| [XY Inputs: Sampler/Scheduler //EasyUse](#node-196) | `easy XYInputs: Sampler/Scheduler` | 62 / 0 | `X_Y` |
| [XY Inputs: Seeds++ Batch //EasyUse](#node-197) | `easy XYInputs: Seeds++ Batch` | 1 / 0 | `X_Y` |
| [XY Inputs: Steps //EasyUse](#node-198) | `easy XYInputs: Steps` | 8 / 0 | `X_Y` |
| [If (🚫Deprecated)](#node-199) | `easy if` | 3 / 0 | `*` |
| [ImageToMask (🚫Deprecated)](#node-200) | `easy imageToMask` | 2 / 0 | `MASK` |

<a name="node-191"></a>

### XY Inputs: NegCond //EasyUse

工作流标识 `easy XYInputs: NegativeCond`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  NegCond //EasyUse"]
    B["negative_1 · CONDITIONING<br/>negative_2 · CONDITIONING<br/>negative_3 · CONDITIONING<br/>negative_4 · CONDITIONING"] -->|可选| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `negative_1` | `CONDITIONING` | 条件数据 |
| 可选 | `negative_2` | `CONDITIONING` | 条件数据 |
| 可选 | `negative_3` | `CONDITIONING` | 条件数据 |
| 可选 | `negative_4` | `CONDITIONING` | 条件数据 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-192"></a>

### XY Inputs: NegCondList //EasyUse

工作流标识 `easy XYInputs: NegativeCondList`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  NegCondList //EasyUse"]
    A["negative · CONDITIONING"] -->|必填| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-193"></a>

### XY Inputs: PosCond //EasyUse

工作流标识 `easy XYInputs: PositiveCond`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  PosCond //EasyUse"]
    B["positive_1 · CONDITIONING<br/>positive_2 · CONDITIONING<br/>positive_3 · CONDITIONING<br/>positive_4 · CONDITIONING"] -->|可选| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `positive_1` | `CONDITIONING` | 条件数据 |
| 可选 | `positive_2` | `CONDITIONING` | 条件数据 |
| 可选 | `positive_3` | `CONDITIONING` | 条件数据 |
| 可选 | `positive_4` | `CONDITIONING` | 条件数据 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-194"></a>

### XY Inputs: PosCondList //EasyUse

工作流标识 `easy XYInputs: PositiveCondList`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  PosCondList //EasyUse"]
    A["positive · CONDITIONING"] -->|必填| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-195"></a>

### XY Inputs: PromptSR //EasyUse

工作流标识 `easy XYInputs: PromptSR`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  PromptSR //EasyUse"]
    A["target_prompt · COMBO<br/>search_txt · STRING<br/>replace_all_text · BOOLEAN<br/>replace_count · INT<br/>另有 29 项"] -->|必填| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `target_prompt` | `COMBO` | 下拉选项 |
| 必填 | `search_txt` | `STRING` | 文本 |
| 必填 | `replace_all_text` | `BOOLEAN` | 布尔值 |
| 必填 | `replace_count` | `INT` | 1 ～ 29 |
| 必填 | `replace_1` | `STRING` | 文本 |
| 必填 | `replace_2` | `STRING` | 文本 |
| 必填 | `replace_3` | `STRING` | 文本 |
| 必填 | `replace_4` | `STRING` | 文本 |
| 必填 | `replace_5` | `STRING` | 文本 |
| 必填 | `replace_6` | `STRING` | 文本 |
| 必填 | `replace_7` | `STRING` | 文本 |
| 必填 | `replace_8` | `STRING` | 文本 |
| 必填 | `replace_9` | `STRING` | 文本 |
| 必填 | `replace_10` | `STRING` | 文本 |
| 必填 | `replace_11` | `STRING` | 文本 |
| 必填 | `replace_12` | `STRING` | 文本 |
| 必填 | `replace_13` | `STRING` | 文本 |
| 必填 | `replace_14` | `STRING` | 文本 |
| 必填 | `replace_15` | `STRING` | 文本 |
| 必填 | `replace_16` | `STRING` | 文本 |
| 必填 | `replace_17` | `STRING` | 文本 |
| 必填 | `replace_18` | `STRING` | 文本 |
| 必填 | `replace_19` | `STRING` | 文本 |
| 必填 | `replace_20` | `STRING` | 文本 |
| 必填 | `replace_21` | `STRING` | 文本 |
| 必填 | `replace_22` | `STRING` | 文本 |
| 必填 | `replace_23` | `STRING` | 文本 |
| 必填 | `replace_24` | `STRING` | 文本 |
| 必填 | `replace_25` | `STRING` | 文本 |
| 必填 | `replace_26` | `STRING` | 文本 |
| 必填 | `replace_27` | `STRING` | 文本 |
| 必填 | `replace_28` | `STRING` | 文本 |
| 必填 | `replace_29` | `STRING` | 文本 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-196"></a>

### XY Inputs: Sampler/Scheduler //EasyUse

工作流标识 `easy XYInputs: Sampler/Scheduler`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  Sampler/Scheduler //EasyUse"]
    A["target_parameter · COMBO<br/>input_count · INT<br/>sampler_1 · COMBO<br/>scheduler_1 · COMBO<br/>另有 58 项"] -->|必填| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `target_parameter` | `COMBO` | 下拉选项 |
| 必填 | `input_count` | `INT` | 1 ～ 30 |
| 必填 | `sampler_1` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_1` | `COMBO` | 下拉选项 |
| 必填 | `sampler_2` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_2` | `COMBO` | 下拉选项 |
| 必填 | `sampler_3` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_3` | `COMBO` | 下拉选项 |
| 必填 | `sampler_4` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_4` | `COMBO` | 下拉选项 |
| 必填 | `sampler_5` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_5` | `COMBO` | 下拉选项 |
| 必填 | `sampler_6` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_6` | `COMBO` | 下拉选项 |
| 必填 | `sampler_7` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_7` | `COMBO` | 下拉选项 |
| 必填 | `sampler_8` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_8` | `COMBO` | 下拉选项 |
| 必填 | `sampler_9` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_9` | `COMBO` | 下拉选项 |
| 必填 | `sampler_10` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_10` | `COMBO` | 下拉选项 |
| 必填 | `sampler_11` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_11` | `COMBO` | 下拉选项 |
| 必填 | `sampler_12` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_12` | `COMBO` | 下拉选项 |
| 必填 | `sampler_13` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_13` | `COMBO` | 下拉选项 |
| 必填 | `sampler_14` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_14` | `COMBO` | 下拉选项 |
| 必填 | `sampler_15` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_15` | `COMBO` | 下拉选项 |
| 必填 | `sampler_16` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_16` | `COMBO` | 下拉选项 |
| 必填 | `sampler_17` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_17` | `COMBO` | 下拉选项 |
| 必填 | `sampler_18` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_18` | `COMBO` | 下拉选项 |
| 必填 | `sampler_19` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_19` | `COMBO` | 下拉选项 |
| 必填 | `sampler_20` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_20` | `COMBO` | 下拉选项 |
| 必填 | `sampler_21` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_21` | `COMBO` | 下拉选项 |
| 必填 | `sampler_22` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_22` | `COMBO` | 下拉选项 |
| 必填 | `sampler_23` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_23` | `COMBO` | 下拉选项 |
| 必填 | `sampler_24` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_24` | `COMBO` | 下拉选项 |
| 必填 | `sampler_25` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_25` | `COMBO` | 下拉选项 |
| 必填 | `sampler_26` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_26` | `COMBO` | 下拉选项 |
| 必填 | `sampler_27` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_27` | `COMBO` | 下拉选项 |
| 必填 | `sampler_28` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_28` | `COMBO` | 下拉选项 |
| 必填 | `sampler_29` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_29` | `COMBO` | 下拉选项 |
| 必填 | `sampler_30` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_30` | `COMBO` | 下拉选项 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-197"></a>

### XY Inputs: Seeds++ Batch //EasyUse

工作流标识 `easy XYInputs: Seeds++ Batch`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  Seeds++ Batch //EasyUse"]
    A["batch_count · INT"] -->|必填| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_count` | `INT` | 1 ～ 50 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-198"></a>

### XY Inputs: Steps //EasyUse

工作流标识 `easy XYInputs: Steps`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  Steps //EasyUse"]
    A["target_parameter · COMBO<br/>batch_count · INT<br/>first_step · INT<br/>last_step · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `target_parameter` | `COMBO` | 下拉选项 |
| 必填 | `batch_count` | `INT` | 0 ～ 50 |
| 必填 | `first_step` | `INT` | 1 ～ 10000 |
| 必填 | `last_step` | `INT` | 1 ～ 10000 |
| 必填 | `first_start_step` | `INT` | 0 ～ 10000 |
| 必填 | `last_start_step` | `INT` | 0 ～ 10000 |
| 必填 | `first_end_step` | `INT` | 0 ～ 10000 |
| 必填 | `last_end_step` | `INT` | 0 ～ 10000 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-199"></a>

### If (🚫Deprecated)

工作流标识 `easy if`　·　菜单 `EasyUse/🚫 Deprecated`

```mermaid
flowchart LR
    N["If ( Deprecated)"]
    A["any · *<br/>if · *<br/>else · *"] -->|必填| N
    N -->|输出| Z["端口 · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 必填 | `if` | `*` | 通配类型 |
| 必填 | `else` | `*` | 通配类型 |
| 输出 1 | `?` | `*` | 通配类型 |

<a name="node-200"></a>

### ImageToMask (🚫Deprecated)

工作流标识 `easy imageToMask`　·　菜单 `EasyUse/🚫 Deprecated`

```mermaid
flowchart LR
    N["ImageToMask ( Deprecated)"]
    A["image · IMAGE<br/>channel · COMBO"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `channel` | `COMBO` | 下拉选项 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)
