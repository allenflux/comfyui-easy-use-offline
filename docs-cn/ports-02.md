# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Easy Apply IPAdapter (FaceID Kolors)](#node-11) | `easy ipadapterApplyFaceIDKolors` | 17 / 4 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (From Params)](#node-12) | `easy ipadapterApplyFromParams` | 6 / 2 | `MODEL` · `IPADAPTER` |
| [Easy Apply IPAdapter (Regional)](#node-13) | `easy ipadapterApplyRegional` | 9 / 2 | `PIPE_LINE` · `IPADAPTER_PARAMS` · `CONDITIONING` |
| [Easy Apply IPAdapter (StyleComposition)](#node-14) | `easy ipadapterStyleComposition` | 11 / 5 | `MODEL` · `IPADAPTER` |
| [Easy Apply LoraPrompt](#node-15) | `easy loraPromptApply` | 3 / 1 | `MODEL` · `CLIP` · `STRING` |
| [Easy Apply LoraStack](#node-16) | `easy loraStackApply` | 2 / 1 | `MODEL` · `CLIP` |
| [Easy Apply PuLID](#node-17) | `easy pulIDApply` | 8 / 1 | `MODEL` |
| [Easy Apply PuLID (Advanced)](#node-18) | `easy pulIDApplyADV` | 10 / 1 | `MODEL` |
| [Easy Apply StyleAlign](#node-19) | `easy styleAlignedBatchAlign` | 4 / 0 | `MODEL` |
| [DetailerFix](#node-20) | `easy detailerFix` | 4 / 1 | `PIPE_LINE` · `IMAGE` |

<a name="node-11"></a>

### Easy Apply IPAdapter (FaceID Kolors)

工作流标识 `easy ipadapterApplyFaceIDKolors`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply IPAdapter (FaceID Kolors)"]
    A["model · MODEL<br/>image · IMAGE<br/>preset · COMBO<br/>lora_strength · FLOAT<br/>另有 13 项"] -->|必填| N
    B["image_negative · IMAGE<br/>attn_mask · MASK<br/>clip_vision · CLIP_VISION<br/>optional_ipadapter · IPADAPTER"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>images · IMAGE<br/>masks · MASK<br/>ipadapter · IPADAPTER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `lora_strength` | `FLOAT` | 0 ～ 1 |
| 必填 | `provider` | `COMBO` | 下拉选项 |
| 必填 | `weight` | `FLOAT` | -1 ～ 3 |
| 必填 | `weight_faceidv2` | `FLOAT` | -1 ～ 5.0 |
| 必填 | `weight_kolors` | `FLOAT` | -1 ～ 5.0 |
| 必填 | `weight_type` | `COMBO` | 下拉选项 |
| 必填 | `combine_embeds` | `COMBO` | 下拉选项 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `embeds_scaling` | `COMBO` | 下拉选项 |
| 必填 | `cache_mode` | `COMBO` | 下拉选项 |
| 必填 | `use_tiled` | `BOOLEAN` | 布尔值 |
| 必填 | `use_batch` | `BOOLEAN` | 布尔值 |
| 必填 | `sharpening` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `image_negative` | `IMAGE` | 图像批次 |
| 可选 | `attn_mask` | `MASK` | 遮罩 |
| 可选 | `clip_vision` | `CLIP_VISION` | — |
| 可选 | `optional_ipadapter` | `IPADAPTER` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `images` | `IMAGE` | 图像批次 |
| 输出 3 | `masks` | `MASK` | 遮罩 |
| 输出 4 | `ipadapter` | `IPADAPTER` | — |

<a name="node-12"></a>

### Easy Apply IPAdapter (From Params)

工作流标识 `easy ipadapterApplyFromParams`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply IPAdapter (From Params)"]
    A["model · MODEL<br/>preset · COMBO<br/>ipadapter_params · IPADAPTER_PARAMS<br/>combine_embeds · COMBO<br/>另有 2 项"] -->|必填| N
    B["optional_ipadapter · IPADAPTER<br/>image_negative · IMAGE"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>ipadapter · IPADAPTER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `ipadapter_params` | `IPADAPTER_PARAMS` | — |
| 必填 | `combine_embeds` | `COMBO` | 下拉选项 |
| 必填 | `embeds_scaling` | `COMBO` | 下拉选项 |
| 必填 | `cache_mode` | `COMBO` | 下拉选项 |
| 可选 | `optional_ipadapter` | `IPADAPTER` | — |
| 可选 | `image_negative` | `IMAGE` | 图像批次 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `ipadapter` | `IPADAPTER` | — |

<a name="node-13"></a>

### Easy Apply IPAdapter (Regional)

工作流标识 `easy ipadapterApplyRegional`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply IPAdapter (Regional)"]
    A["pipe · PIPE_LINE<br/>image · IMAGE<br/>positive · STRING<br/>negative · STRING<br/>另有 5 项"] -->|必填| N
    B["mask · MASK<br/>optional_ipadapter_params · IPADAPTER_PARAMS"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>ipadapter_params · IPADAPTER_PARAMS<br/>positive · CONDITIONING<br/>negative · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `negative` | `STRING` | 文本 |
| 必填 | `image_weight` | `FLOAT` | -1.0 ～ 3.0 |
| 必填 | `prompt_weight` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `weight_type` | `COMBO` | 下拉选项 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `optional_ipadapter_params` | `IPADAPTER_PARAMS` | — |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `ipadapter_params` | `IPADAPTER_PARAMS` | — |
| 输出 3 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 4 | `negative` | `CONDITIONING` | 条件数据 |

<a name="node-14"></a>

### Easy Apply IPAdapter (StyleComposition)

工作流标识 `easy ipadapterStyleComposition`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply IPAdapter (StyleComposition)"]
    A["model · MODEL<br/>image_style · IMAGE<br/>preset · COMBO<br/>weight_style · FLOAT<br/>另有 7 项"] -->|必填| N
    B["image_composition · IMAGE<br/>image_negative · IMAGE<br/>attn_mask · MASK<br/>clip_vision · CLIP_VISION<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>ipadapter · IPADAPTER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `image_style` | `IMAGE` | 图像批次 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `weight_style` | `FLOAT` | -1 ～ 5 |
| 必填 | `weight_composition` | `FLOAT` | -1 ～ 5 |
| 必填 | `expand_style` | `BOOLEAN` | 布尔值 |
| 必填 | `combine_embeds` | `COMBO` | 下拉选项 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `embeds_scaling` | `COMBO` | 下拉选项 |
| 必填 | `cache_mode` | `COMBO` | 下拉选项 |
| 可选 | `image_composition` | `IMAGE` | 图像批次 |
| 可选 | `image_negative` | `IMAGE` | 图像批次 |
| 可选 | `attn_mask` | `MASK` | 遮罩 |
| 可选 | `clip_vision` | `CLIP_VISION` | — |
| 可选 | `optional_ipadapter` | `IPADAPTER` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `ipadapter` | `IPADAPTER` | — |

<a name="node-15"></a>

### Easy Apply LoraPrompt

工作流标识 `easy loraPromptApply`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply LoraPrompt"]
    A["model · MODEL<br/>clip · CLIP<br/>positive · STRING"] -->|必填| N
    B["negative · STRING"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>positive · STRING<br/>negative · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `positive` | `STRING` | 接线输入 |
| 可选 | `negative` | `STRING` | 接线输入 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `positive` | `STRING` | 文本 |
| 输出 4 | `negative` | `STRING` | 文本 |

<a name="node-16"></a>

### Easy Apply LoraStack

工作流标识 `easy loraStackApply`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply LoraStack"]
    A["lora_stack · LORA_STACK<br/>model · MODEL"] -->|必填| N
    B["optional_clip · CLIP"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_stack` | `LORA_STACK` | — |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 可选 | `optional_clip` | `CLIP` | 文本编码器 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |

<a name="node-17"></a>

### Easy Apply PuLID

工作流标识 `easy pulIDApply`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply PuLID"]
    A["model · MODEL<br/>pulid_file · COMBO<br/>insightface · COMBO<br/>image · IMAGE<br/>另有 4 项"] -->|必填| N
    B["attn_mask · MASK"] -->|可选| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `pulid_file` | `COMBO` | 下拉选项 |
| 必填 | `insightface` | `COMBO` | 下拉选项 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `method` | `COMBO` | `fidelity` / `style` / `neutral` |
| 必填 | `weight` | `FLOAT` | -1.0 ～ 5.0 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `attn_mask` | `MASK` | 遮罩 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-18"></a>

### Easy Apply PuLID (Advanced)

工作流标识 `easy pulIDApplyADV`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply PuLID (Advanced)"]
    A["model · MODEL<br/>pulid_file · COMBO<br/>insightface · COMBO<br/>image · IMAGE<br/>另有 6 项"] -->|必填| N
    B["attn_mask · MASK"] -->|可选| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `pulid_file` | `COMBO` | 下拉选项 |
| 必填 | `insightface` | `COMBO` | 下拉选项 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `weight` | `FLOAT` | -1.0 ～ 5.0 |
| 必填 | `projection` | `COMBO` | 下拉选项 |
| 必填 | `fidelity` | `INT` | 0 ～ 32 |
| 必填 | `noise` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `attn_mask` | `MASK` | 遮罩 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-19"></a>

### Easy Apply StyleAlign

工作流标识 `easy styleAlignedBatchAlign`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply StyleAlign"]
    A["model · MODEL<br/>share_norm · COMBO<br/>share_attn · COMBO<br/>scale · FLOAT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `share_norm` | `COMBO` | 下拉选项 |
| 必填 | `share_attn` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0 ～ 1.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-20"></a>

### DetailerFix

工作流标识 `easy detailerFix`　·　菜单 `EasyUse/Fix`

```mermaid
flowchart LR
    N["DetailerFix"]
    A["pipe · PIPE_LINE<br/>image_output · COMBO<br/>link_id · INT<br/>save_prefix · STRING"] -->|必填| N
    B["model · MODEL"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>image · IMAGE<br/>cropped_refined · IMAGE<br/>cropped_enhanced_alpha · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `image` | `IMAGE` | 图像批次 |
| 输出 3 | `cropped_refined` | `IMAGE` | 列表 |
| 输出 4 | `cropped_enhanced_alpha` | `IMAGE` | 列表 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
