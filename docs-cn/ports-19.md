# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Show Loader Settings Names](#node-181) | `easy showLoaderSettingsNames` | 1 / 0 | `STRING` |
| [Table Editor](#node-182) | `easy tableEditor` | 1 / 0 | `STRING` · `IMAGE` |
| [XY Inputs: CFG Scale //EasyUse](#node-183) | `easy XYInputs: CFG Scale` | 3 / 0 | `X_Y` |
| [XY Inputs: Checkpoint //EasyUse](#node-184) | `easy XYInputs: Checkpoint` | 32 / 1 | `X_Y` |
| [XY Inputs: Controlnet //EasyUse](#node-185) | `easy XYInputs: ControlNet` | 13 / 1 | `X_Y` |
| [XY Inputs: Denoise //EasyUse](#node-186) | `easy XYInputs: Denoise` | 3 / 0 | `X_Y` |
| [XY Inputs: Diffusion Model //EasyUse](#node-187) | `easy XYInputs: DiffusionModel` | 31 / 0 | `X_Y` |
| [XY Inputs: Flux Guidance //EasyUse](#node-188) | `easy XYInputs: FluxGuidance` | 3 / 0 | `X_Y` |
| [XY Inputs: Lora //EasyUse](#node-189) | `easy XYInputs: Lora` | 34 / 2 | `X_Y` |
| [XY Inputs: ModelMergeBlocks //EasyUse](#node-190) | `easy XYInputs: ModelMergeBlocks` | 5 / 0 | `X_Y` |

<a name="node-181"></a>

### Show Loader Settings Names

工作流标识 `easy showLoaderSettingsNames`　·　菜单 `EasyUse/Util`

```mermaid
flowchart LR
    N["Show Loader Settings Names"]
    A["pipe · PIPE_LINE"] -->|必填| N
    N -->|输出| Z["ckpt_name · STRING<br/>vae_name · STRING<br/>lora_name · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 输出 1 | `ckpt_name` | `STRING` | 文本 |
| 输出 2 | `vae_name` | `STRING` | 文本 |
| 输出 3 | `lora_name` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-182"></a>

### Table Editor

工作流标识 `easy tableEditor`　·　菜单 `EasyUse/Util`

```mermaid
flowchart LR
    N["Table Editor"]
    A["table_data · EASY_TABLE_EDITOR"] -->|必填| N
    N -->|输出| Z["markdown · STRING<br/>image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `table_data` | `EASY_TABLE_EDITOR` | — |
| 输出 1 | `markdown` | `STRING` | 文本 |
| 输出 2 | `image` | `IMAGE` | 图像批次 |

<a name="node-183"></a>

### XY Inputs: CFG Scale //EasyUse

工作流标识 `easy XYInputs: CFG Scale`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  CFG Scale //EasyUse"]
    A["batch_count · INT<br/>first_cfg · FLOAT<br/>last_cfg · FLOAT"] -->|必填| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_count` | `INT` | 0 ～ 50 |
| 必填 | `first_cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `last_cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-184"></a>

### XY Inputs: Checkpoint //EasyUse

工作流标识 `easy XYInputs: Checkpoint`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  Checkpoint //EasyUse"]
    A["input_mode · COMBO<br/>ckpt_count · INT<br/>ckpt_name_1 · COMBO<br/>clip_skip_1 · INT<br/>另有 28 项"] -->|必填| N
    B["optional_lora_stack · LORA_STACK"] -->|可选| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_mode` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_count` | `INT` | 0 ～ 10 |
| 必填 | `ckpt_name_1` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip_1` | `INT` | -24 ～ -1 |
| 必填 | `vae_name_1` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_name_2` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip_2` | `INT` | -24 ～ -1 |
| 必填 | `vae_name_2` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_name_3` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip_3` | `INT` | -24 ～ -1 |
| 必填 | `vae_name_3` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_name_4` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip_4` | `INT` | -24 ～ -1 |
| 必填 | `vae_name_4` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_name_5` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip_5` | `INT` | -24 ～ -1 |
| 必填 | `vae_name_5` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_name_6` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip_6` | `INT` | -24 ～ -1 |
| 必填 | `vae_name_6` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_name_7` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip_7` | `INT` | -24 ～ -1 |
| 必填 | `vae_name_7` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_name_8` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip_8` | `INT` | -24 ～ -1 |
| 必填 | `vae_name_8` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_name_9` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip_9` | `INT` | -24 ～ -1 |
| 必填 | `vae_name_9` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_name_10` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip_10` | `INT` | -24 ～ -1 |
| 必填 | `vae_name_10` | `COMBO` | 下拉选项 |
| 可选 | `optional_lora_stack` | `LORA_STACK` | — |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-185"></a>

### XY Inputs: Controlnet //EasyUse

工作流标识 `easy XYInputs: ControlNet`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  Controlnet //EasyUse"]
    A["control_net_name · COMBO<br/>image · IMAGE<br/>target_parameter · COMBO<br/>batch_count · INT<br/>另有 9 项"] -->|必填| N
    B["control_net · CONTROL_NET"] -->|可选| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `control_net_name` | `COMBO` | 下拉选项 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `target_parameter` | `COMBO` | 下拉选项 |
| 必填 | `batch_count` | `INT` | 1 ～ 30 |
| 必填 | `first_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `last_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `first_start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `last_start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `first_end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `last_end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `control_net` | `CONTROL_NET` | 控制网络 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-186"></a>

### XY Inputs: Denoise //EasyUse

工作流标识 `easy XYInputs: Denoise`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  Denoise //EasyUse"]
    A["batch_count · INT<br/>first_denoise · FLOAT<br/>last_denoise · FLOAT"] -->|必填| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_count` | `INT` | 0 ～ 50 |
| 必填 | `first_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `last_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-187"></a>

### XY Inputs: Diffusion Model //EasyUse

工作流标识 `easy XYInputs: DiffusionModel`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  Diffusion Model //EasyUse"]
    A["model_count · INT<br/>model_name_1 · COMBO<br/>clip_name_1 · COMBO<br/>vae_name_1 · COMBO<br/>另有 27 项"] -->|必填| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_count` | `INT` | 0 ～ 10 |
| 必填 | `model_name_1` | `COMBO` | 下拉选项 |
| 必填 | `clip_name_1` | `COMBO` | 下拉选项 |
| 必填 | `vae_name_1` | `COMBO` | 下拉选项 |
| 必填 | `model_name_2` | `COMBO` | 下拉选项 |
| 必填 | `clip_name_2` | `COMBO` | 下拉选项 |
| 必填 | `vae_name_2` | `COMBO` | 下拉选项 |
| 必填 | `model_name_3` | `COMBO` | 下拉选项 |
| 必填 | `clip_name_3` | `COMBO` | 下拉选项 |
| 必填 | `vae_name_3` | `COMBO` | 下拉选项 |
| 必填 | `model_name_4` | `COMBO` | 下拉选项 |
| 必填 | `clip_name_4` | `COMBO` | 下拉选项 |
| 必填 | `vae_name_4` | `COMBO` | 下拉选项 |
| 必填 | `model_name_5` | `COMBO` | 下拉选项 |
| 必填 | `clip_name_5` | `COMBO` | 下拉选项 |
| 必填 | `vae_name_5` | `COMBO` | 下拉选项 |
| 必填 | `model_name_6` | `COMBO` | 下拉选项 |
| 必填 | `clip_name_6` | `COMBO` | 下拉选项 |
| 必填 | `vae_name_6` | `COMBO` | 下拉选项 |
| 必填 | `model_name_7` | `COMBO` | 下拉选项 |
| 必填 | `clip_name_7` | `COMBO` | 下拉选项 |
| 必填 | `vae_name_7` | `COMBO` | 下拉选项 |
| 必填 | `model_name_8` | `COMBO` | 下拉选项 |
| 必填 | `clip_name_8` | `COMBO` | 下拉选项 |
| 必填 | `vae_name_8` | `COMBO` | 下拉选项 |
| 必填 | `model_name_9` | `COMBO` | 下拉选项 |
| 必填 | `clip_name_9` | `COMBO` | 下拉选项 |
| 必填 | `vae_name_9` | `COMBO` | 下拉选项 |
| 必填 | `model_name_10` | `COMBO` | 下拉选项 |
| 必填 | `clip_name_10` | `COMBO` | 下拉选项 |
| 必填 | `vae_name_10` | `COMBO` | 下拉选项 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-188"></a>

### XY Inputs: Flux Guidance //EasyUse

工作流标识 `easy XYInputs: FluxGuidance`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  Flux Guidance //EasyUse"]
    A["batch_count · INT<br/>first_guidance · FLOAT<br/>last_guidance · FLOAT"] -->|必填| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_count` | `INT` | 0 ～ 50 |
| 必填 | `first_guidance` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `last_guidance` | `FLOAT` | 0.0 ～ 100.0 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-189"></a>

### XY Inputs: Lora //EasyUse

工作流标识 `easy XYInputs: Lora`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  Lora //EasyUse"]
    A["input_mode · COMBO<br/>lora_count · INT<br/>model_strength · FLOAT<br/>clip_strength · FLOAT<br/>另有 30 项"] -->|必填| N
    B["optional_lora_stack · LORA_STACK<br/>display_trigger_word · BOOLEAN"] -->|可选| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_mode` | `COMBO` | 下拉选项 |
| 必填 | `lora_count` | `INT` | 0 ～ 10 |
| 必填 | `model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_name_1` | `COMBO` | 下拉选项 |
| 必填 | `model_str_1` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `clip_str_1` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_name_2` | `COMBO` | 下拉选项 |
| 必填 | `model_str_2` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `clip_str_2` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_name_3` | `COMBO` | 下拉选项 |
| 必填 | `model_str_3` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `clip_str_3` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_name_4` | `COMBO` | 下拉选项 |
| 必填 | `model_str_4` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `clip_str_4` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_name_5` | `COMBO` | 下拉选项 |
| 必填 | `model_str_5` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `clip_str_5` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_name_6` | `COMBO` | 下拉选项 |
| 必填 | `model_str_6` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `clip_str_6` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_name_7` | `COMBO` | 下拉选项 |
| 必填 | `model_str_7` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `clip_str_7` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_name_8` | `COMBO` | 下拉选项 |
| 必填 | `model_str_8` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `clip_str_8` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_name_9` | `COMBO` | 下拉选项 |
| 必填 | `model_str_9` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `clip_str_9` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_name_10` | `COMBO` | 下拉选项 |
| 必填 | `model_str_10` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `clip_str_10` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `optional_lora_stack` | `LORA_STACK` | — |
| 可选 | `display_trigger_word` | `BOOLEAN` | 布尔值 |
| 输出 1 | `X or Y` | `X_Y` | — |

<a name="node-190"></a>

### XY Inputs: ModelMergeBlocks //EasyUse

工作流标识 `easy XYInputs: ModelMergeBlocks`　·　菜单 `EasyUse/XY Inputs`

```mermaid
flowchart LR
    N["XY Inputs  ModelMergeBlocks //EasyUse"]
    A["ckpt_name_1 · COMBO<br/>ckpt_name_2 · COMBO<br/>vae_use · COMBO<br/>preset · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["X or Y · X_Y"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name_1` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_name_2` | `COMBO` | 下拉选项 |
| 必填 | `vae_use` | `COMBO` | 下拉选项 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `values` | `STRING` | 文本 |
| 输出 1 | `X or Y` | `X_Y` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)
