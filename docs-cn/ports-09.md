# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [EasyLoraStack](#node-81) | `easy loraStack` | 3 / 41 | `LORA_STACK` |
| [EasyLoraSwitcher](#node-82) | `easy loraSwitcher` | 4 / 51 | `LORA_STACK` · `*` |
| [easy ab](#node-83) | `easy ab` | 2 / 0 | `*` |
| [easy anythingInversedSwitch](#node-84) | `easy anythingInversedSwitch` | 2 / 0 | `*` |
| [easy batchAnything](#node-85) | `easy batchAnything` | 2 / 0 | `*` |
| [easy blocker](#node-86) | `easy blocker` | 2 / 0 | `*` |
| [easy cleanGpuUsed](#node-87) | `easy cleanGpuUsed` | 1 / 0 | `*` |
| [easy clearCacheAll](#node-88) | `easy clearCacheAll` | 1 / 0 | `*` |
| [easy clearCacheKey](#node-89) | `easy clearCacheKey` | 2 / 0 | `*` |
| [easy convertAnything](#node-90) | `easy convertAnything` | 2 / 0 | `*` |

<a name="node-81"></a>

### EasyLoraStack

工作流标识 `easy loraStack`　·　菜单 `EasyUse/Loaders`

```mermaid
flowchart LR
    N["EasyLoraStack"]
    A["toggle · BOOLEAN<br/>mode · COMBO<br/>num_loras · INT"] -->|必填| N
    B["optional_lora_stack · LORA_STACK<br/>lora_1_name · COMBO<br/>lora_1_strength · FLOAT<br/>lora_1_model_strength · FLOAT<br/>另有 37 项"] -->|可选| N
    N -->|输出| Z["lora_stack · LORA_STACK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `toggle` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | `simple` / `advanced` |
| 必填 | `num_loras` | `INT` | 1 ～ 10 |
| 可选 | `optional_lora_stack` | `LORA_STACK` | — |
| 可选 | `lora_1_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_1_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_1_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_1_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_2_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_2_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_2_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_2_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_3_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_3_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_3_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_3_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_4_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_4_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_4_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_4_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_5_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_5_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_5_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_5_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_6_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_6_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_6_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_6_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_7_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_7_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_7_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_7_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_8_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_8_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_8_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_8_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_9_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_9_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_9_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_9_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_10_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_10_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_10_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `lora_10_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `lora_stack` | `LORA_STACK` | — |

<a name="node-82"></a>

### EasyLoraSwitcher

工作流标识 `easy loraSwitcher`　·　菜单 `EasyUse/Loaders`

```mermaid
flowchart LR
    N["EasyLoraSwitcher"]
    A["toggle · BOOLEAN<br/>select · INT<br/>num_loras · INT<br/>lora_strength · FLOAT"] -->|必填| N
    B["optional_lora_stack · LORA_STACK<br/>lora_1_name · COMBO<br/>lora_2_name · COMBO<br/>lora_3_name · COMBO<br/>另有 47 项"] -->|可选| N
    N -->|输出| Z["lora_stack · LORA_STACK<br/>lora_name · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `toggle` | `BOOLEAN` | 布尔值 |
| 必填 | `select` | `INT` | 1 ～ 50 |
| 必填 | `num_loras` | `INT` | 1 ～ 50 |
| 必填 | `lora_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `optional_lora_stack` | `LORA_STACK` | — |
| 可选 | `lora_1_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_2_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_3_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_4_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_5_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_6_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_7_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_8_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_9_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_10_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_11_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_12_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_13_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_14_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_15_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_16_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_17_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_18_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_19_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_20_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_21_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_22_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_23_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_24_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_25_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_26_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_27_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_28_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_29_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_30_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_31_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_32_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_33_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_34_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_35_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_36_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_37_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_38_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_39_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_40_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_41_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_42_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_43_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_44_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_45_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_46_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_47_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_48_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_49_name` | `COMBO` | 下拉选项 |
| 可选 | `lora_50_name` | `COMBO` | 下拉选项 |
| 输出 1 | `lora_stack` | `LORA_STACK` | — |
| 输出 2 | `lora_name` | `*` | 通配类型 |

<a name="node-83"></a>

### easy ab

工作流标识 `easy ab`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy ab"]
    A["A or B · BOOLEAN<br/>in · *"] -->|必填| N
    N -->|输出| Z["A · *<br/>B · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `A or B` | `BOOLEAN` | 布尔值 |
| 必填 | `in` | `*` | 通配类型 |
| 输出 1 | `A` | `*` | 通配类型 |
| 输出 2 | `B` | `*` | 通配类型 |

<a name="node-84"></a>

### easy anythingInversedSwitch

工作流标识 `easy anythingInversedSwitch`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy anythingInversedSwitch"]
    A["index · INT<br/>in · *"] -->|必填| N
    N -->|输出| Z["out0 · *<br/>out1 · *<br/>out2 · *<br/>out3 · *<br/>另有 16 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `index` | `INT` | 0 ～ 9 |
| 必填 | `in` | `*` | 通配类型 |
| 输出 1 | `out0` | `*` | 通配类型 |
| 输出 2 | `out1` | `*` | 通配类型 |
| 输出 3 | `out2` | `*` | 通配类型 |
| 输出 4 | `out3` | `*` | 通配类型 |
| 输出 5 | `out4` | `*` | 通配类型 |
| 输出 6 | `out5` | `*` | 通配类型 |
| 输出 7 | `out6` | `*` | 通配类型 |
| 输出 8 | `out7` | `*` | 通配类型 |
| 输出 9 | `out8` | `*` | 通配类型 |
| 输出 10 | `out9` | `*` | 通配类型 |
| 输出 11 | `out10` | `*` | 通配类型 |
| 输出 12 | `out11` | `*` | 通配类型 |
| 输出 13 | `out12` | `*` | 通配类型 |
| 输出 14 | `out13` | `*` | 通配类型 |
| 输出 15 | `out14` | `*` | 通配类型 |
| 输出 16 | `out15` | `*` | 通配类型 |
| 输出 17 | `out16` | `*` | 通配类型 |
| 输出 18 | `out17` | `*` | 通配类型 |
| 输出 19 | `out18` | `*` | 通配类型 |
| 输出 20 | `out19` | `*` | 通配类型 |

<a name="node-85"></a>

### easy batchAnything

工作流标识 `easy batchAnything`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy batchAnything"]
    A["any_1 · *<br/>any_2 · *"] -->|必填| N
    N -->|输出| Z["batch · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any_1` | `*` | 通配类型 |
| 必填 | `any_2` | `*` | 通配类型 |
| 输出 1 | `batch` | `*` | 通配类型 |

<a name="node-86"></a>

### easy blocker

工作流标识 `easy blocker`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy blocker"]
    A["continue · BOOLEAN<br/>in · *"] -->|必填| N
    N -->|输出| Z["out · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `continue` | `BOOLEAN` | 布尔值 |
| 必填 | `in` | `*` | 通配类型 |
| 输出 1 | `out` | `*` | 通配类型 |

<a name="node-87"></a>

### easy cleanGpuUsed

工作流标识 `easy cleanGpuUsed`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy cleanGpuUsed"]
    A["anything · *"] -->|必填| N
    N -->|输出| Z["output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 通配类型 |
| 输出 1 | `output` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-88"></a>

### easy clearCacheAll

工作流标识 `easy clearCacheAll`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy clearCacheAll"]
    A["anything · *"] -->|必填| N
    N -->|输出| Z["output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 通配类型 |
| 输出 1 | `output` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-89"></a>

### easy clearCacheKey

工作流标识 `easy clearCacheKey`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy clearCacheKey"]
    A["anything · *<br/>cache_key · STRING"] -->|必填| N
    N -->|输出| Z["output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 通配类型 |
| 必填 | `cache_key` | `STRING` | 文本 |
| 输出 1 | `output` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-90"></a>

### easy convertAnything

工作流标识 `easy convertAnything`　·　菜单 `EasyUse/Logic`

```mermaid
flowchart LR
    N["easy convertAnything"]
    A["*<br/>output_type · COMBO"] -->|必填| N
    N -->|输出| Z["output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `*` | `*` | 通配类型 |
| 必填 | `output_type` | `COMBO` | 下拉选项 |
| 输出 1 | `output` | `*` | 通配类型 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
