# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [EasyKSampler (Tiled Decode)](#node-171) | `easy kSamplerTiled` | 5 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyUnSampler](#node-172) | `easy unSampler` | 6 / 5 | `PIPE_LINE` · `LATENT` |
| [EasyGlobalSeed](#node-173) | `easy globalSeed` | 4 / 0 | 执行终点 |
| [EasySeed](#node-174) | `easy seed` | 1 / 0 | `INT` |
| [EasySeedList](#node-175) | `easy seedList` | 5 / 0 | `INT` |
| [Human Segmentation](#node-176) | `easy humanSegmentation` | 5 / 0 | `IMAGE` · `MASK` · `BBOX` |
| [Ckpt Names](#node-177) | `easy ckptNames` | 1 / 0 | `*` |
| [ControlNet Names](#node-178) | `easy controlnetNames` | 1 / 0 | `*` |
| [Easy Slider Control](#node-179) | `easy sliderControl` | 2 / 0 | `STRING` |
| [Lora Names](#node-180) | `easy loraNames` | 1 / 0 | `*` |

<a name="node-171"></a>

### EasyKSampler (Tiled Decode)

工作流标识 `easy kSamplerTiled`　·　菜单 `EasyUse/Sampler`

```mermaid
flowchart LR
    N["EasyKSampler (Tiled Decode)"]
    A["pipe · PIPE_LINE<br/>tile_size · INT<br/>image_output · COMBO<br/>link_id · INT<br/>另有 1 项"] -->|必填| N
    B["model · MODEL"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `tile_size` | `INT` | 320 ～ 4096 |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-172"></a>

### EasyUnSampler

工作流标识 `easy unSampler`　·　菜单 `EasyUse/Sampler`

```mermaid
flowchart LR
    N["EasyUnSampler"]
    A["steps · INT<br/>end_at_step · INT<br/>cfg · FLOAT<br/>sampler_name · COMBO<br/>另有 2 项"] -->|必填| N
    B["pipe · PIPE_LINE<br/>optional_model · MODEL<br/>optional_positive · CONDITIONING<br/>optional_negative · CONDITIONING<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `end_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `normalize` | `COMBO` | 下拉选项 |
| 可选 | `pipe` | `PIPE_LINE` | — |
| 可选 | `optional_model` | `MODEL` | 扩散模型 |
| 可选 | `optional_positive` | `CONDITIONING` | 条件数据 |
| 可选 | `optional_negative` | `CONDITIONING` | 条件数据 |
| 可选 | `optional_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-173"></a>

### EasyGlobalSeed

工作流标识 `easy globalSeed`　·　菜单 `EasyUse/Seed`

```mermaid
flowchart LR
    N["EasyGlobalSeed"]
    A["value · INT<br/>mode · BOOLEAN<br/>action · COMBO<br/>last_seed · STRING"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `INT` | 整数 |
| 必填 | `mode` | `BOOLEAN` | 布尔值 |
| 必填 | `action` | `COMBO` | 下拉选项 |
| 必填 | `last_seed` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-174"></a>

### EasySeed

工作流标识 `easy seed`　·　菜单 `EasyUse/Seed`

```mermaid
flowchart LR
    N["EasySeed"]
    A["seed · INT"] -->|必填| N
    N -->|输出| Z["seed · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `seed` | `INT` | 整数 |

<a name="node-175"></a>

### EasySeedList

工作流标识 `easy seedList`　·　菜单 `EasyUse/Seed`

```mermaid
flowchart LR
    N["EasySeedList"]
    A["min_num · INT<br/>max_num · INT<br/>method · COMBO<br/>total · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["seed · INT<br/>total · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `min_num` | `INT` | 整数 |
| 必填 | `max_num` | `INT` | 整数 |
| 必填 | `method` | `COMBO` | `random` / `increment` / `decrement` |
| 必填 | `total` | `INT` | 1 ～ 100000 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `seed` | `INT` | 整数 |
| 输出 2 | `total` | `INT` | 整数 |

<a name="node-176"></a>

### Human Segmentation

工作流标识 `easy humanSegmentation`　·　菜单 `EasyUse/Segmentation`

```mermaid
flowchart LR
    N["Human Segmentation"]
    A["image · IMAGE<br/>method · COMBO<br/>confidence · FLOAT<br/>crop_multi · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>bbox · BBOX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `method` | `COMBO` | 下拉选项 |
| 必填 | `confidence` | `FLOAT` | 0.05 ～ 0.95 |
| 必填 | `crop_multi` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_components` | `EASY_COMBO` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `bbox` | `BBOX` | — |

<a name="node-177"></a>

### Ckpt Names

工作流标识 `easy ckptNames`　·　菜单 `EasyUse/Util`

```mermaid
flowchart LR
    N["Ckpt Names"]
    A["ckpt_name · COMBO"] -->|必填| N
    N -->|输出| Z["ckpt_name · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 输出 1 | `ckpt_name` | `*` | 通配类型 |

<a name="node-178"></a>

### ControlNet Names

工作流标识 `easy controlnetNames`　·　菜单 `EasyUse/Util`

```mermaid
flowchart LR
    N["ControlNet Names"]
    A["controlnet_name · COMBO"] -->|必填| N
    N -->|输出| Z["controlnet_name · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `controlnet_name` | `COMBO` | 下拉选项 |
| 输出 1 | `controlnet_name` | `*` | 通配类型 |

<a name="node-179"></a>

### Easy Slider Control

工作流标识 `easy sliderControl`　·　菜单 `EasyUse/Util`

```mermaid
flowchart LR
    N["Easy Slider Control"]
    A["mode · COMBO<br/>model_type · COMBO"] -->|必填| N
    N -->|输出| Z["layer_weights · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model_type` | `COMBO` | 下拉选项 |
| 输出 1 | `layer_weights` | `STRING` | 文本 |

<a name="node-180"></a>

### Lora Names

工作流标识 `easy loraNames`　·　菜单 `EasyUse/Util`

```mermaid
flowchart LR
    N["Lora Names"]
    A["lora_name · COMBO"] -->|必填| N
    N -->|输出| Z["lora_name · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 输出 1 | `lora_name` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)
