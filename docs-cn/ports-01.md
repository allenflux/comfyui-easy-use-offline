# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [JoyCaption2 (BizyAIR)](#node-1) | `easy joyCaption2API` | 9 / 1 | `STRING` |
| [JoyCaption3 (BizyAIR)](#node-2) | `easy joyCaption3API` | 9 / 1 | `STRING` |
| [Easy Apply CnetStack](#node-3) | `easy controlnetStackApply` | 2 / 0 | `PIPE_LINE` |
| [Easy Apply ICLight](#node-4) | `easy icLightApply` | 7 / 0 | `MODEL` · `IMAGE` |
| [Easy Apply InstantID](#node-5) | `easy instantIDApply` | 11 / 3 | `PIPE_LINE` · `MODEL` · `CONDITIONING` |
| [Easy Apply InstantID (Advanced)](#node-6) | `easy instantIDApplyADV` | 11 / 5 | `PIPE_LINE` · `MODEL` · `CONDITIONING` |
| [Easy Apply IPAdapter](#node-7) | `easy ipadapterApply` | 11 / 2 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (Advanced)](#node-8) | `easy ipadapterApplyADV` | 16 / 5 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (Embeds)](#node-9) | `easy ipadapterApplyEmbeds` | 9 / 2 | `MODEL` · `IPADAPTER` |
| [Easy Apply IPAdapter (Encoder)](#node-10) | `easy ipadapterApplyEncoder` | 5 / 15 | `MODEL` · `CLIP_VISION` · `IPADAPTER` … |

<a name="node-1"></a>

### JoyCaption2 (BizyAIR)

工作流标识 `easy joyCaption2API`　·　菜单 `EasyUse/API`

```mermaid
flowchart LR
    N["JoyCaption2 (BizyAIR)"]
    A["image · IMAGE<br/>do_sample · COMBO<br/>temperature · FLOAT<br/>max_tokens · INT<br/>另有 5 项"] -->|必填| N
    B["apikey_override · STRING"] -->|可选| N
    N -->|输出| Z["caption · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `do_sample` | `COMBO` | 下拉选项 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `max_tokens` | `INT` | 16 ～ 512 |
| 必填 | `caption_type` | `COMBO` | 下拉选项 |
| 必填 | `caption_length` | `COMBO` | 下拉选项 |
| 必填 | `extra_options` | `STRING` | 文本 |
| 必填 | `name_input` | `STRING` | 文本 |
| 必填 | `custom_prompt` | `STRING` | 文本 |
| 可选 | `apikey_override` | `STRING` | 接线输入 |
| 输出 1 | `caption` | `STRING` | 文本 |

<a name="node-2"></a>

### JoyCaption3 (BizyAIR)

工作流标识 `easy joyCaption3API`　·　菜单 `EasyUse/API`

```mermaid
flowchart LR
    N["JoyCaption3 (BizyAIR)"]
    A["image · IMAGE<br/>do_sample · COMBO<br/>temperature · FLOAT<br/>max_tokens · INT<br/>另有 5 项"] -->|必填| N
    B["apikey_override · STRING"] -->|可选| N
    N -->|输出| Z["caption · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `do_sample` | `COMBO` | 下拉选项 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `max_tokens` | `INT` | 16 ～ 512 |
| 必填 | `caption_type` | `COMBO` | 下拉选项 |
| 必填 | `caption_length` | `COMBO` | 下拉选项 |
| 必填 | `extra_options` | `STRING` | 文本 |
| 必填 | `name_input` | `STRING` | 文本 |
| 必填 | `custom_prompt` | `STRING` | 文本 |
| 可选 | `apikey_override` | `STRING` | 接线输入 |
| 输出 1 | `caption` | `STRING` | 文本 |

<a name="node-3"></a>

### Easy Apply CnetStack

工作流标识 `easy controlnetStackApply`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply CnetStack"]
    A["controlnet_stack · CONTROL_NET_STACK<br/>pipe · PIPE_LINE"] -->|必填| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `controlnet_stack` | `CONTROL_NET_STACK` | — |
| 必填 | `pipe` | `PIPE_LINE` | — |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-4"></a>

### Easy Apply ICLight

工作流标识 `easy icLightApply`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply ICLight"]
    A["mode · COMBO<br/>model · MODEL<br/>image · IMAGE<br/>vae · VAE<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>lighting_image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `lighting` | `COMBO` | 下拉选项 |
| 必填 | `source` | `COMBO` | 下拉选项 |
| 必填 | `remove_bg` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `lighting_image` | `IMAGE` | 图像批次 |

<a name="node-5"></a>

### Easy Apply InstantID

工作流标识 `easy instantIDApply`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply InstantID"]
    A["pipe · PIPE_LINE<br/>image · IMAGE<br/>instantid_file · COMBO<br/>insightface · COMBO<br/>另有 7 项"] -->|必填| N
    B["image_kps · IMAGE<br/>mask · MASK<br/>control_net · CONTROL_NET"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `instantid_file` | `COMBO` | 下拉选项 |
| 必填 | `insightface` | `COMBO` | 下拉选项 |
| 必填 | `control_net_name` | `COMBO` | 下拉选项 |
| 必填 | `cn_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `cn_soft_weights` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `weight` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `noise` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `image_kps` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `control_net` | `CONTROL_NET` | 控制网络 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 4 | `negative` | `CONDITIONING` | 条件数据 |

<a name="node-6"></a>

### Easy Apply InstantID (Advanced)

工作流标识 `easy instantIDApplyADV`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply InstantID (Advanced)"]
    A["pipe · PIPE_LINE<br/>image · IMAGE<br/>instantid_file · COMBO<br/>insightface · COMBO<br/>另有 7 项"] -->|必填| N
    B["image_kps · IMAGE<br/>mask · MASK<br/>control_net · CONTROL_NET<br/>positive · CONDITIONING<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `instantid_file` | `COMBO` | 下拉选项 |
| 必填 | `insightface` | `COMBO` | 下拉选项 |
| 必填 | `control_net_name` | `COMBO` | 下拉选项 |
| 必填 | `cn_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `cn_soft_weights` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `weight` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `noise` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `image_kps` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `control_net` | `CONTROL_NET` | 控制网络 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 4 | `negative` | `CONDITIONING` | 条件数据 |

<a name="node-7"></a>

### Easy Apply IPAdapter

工作流标识 `easy ipadapterApply`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply IPAdapter"]
    A["model · MODEL<br/>image · IMAGE<br/>preset · COMBO<br/>lora_strength · FLOAT<br/>另有 7 项"] -->|必填| N
    B["attn_mask · MASK<br/>optional_ipadapter · IPADAPTER"] -->|可选| N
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
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `cache_mode` | `COMBO` | 下拉选项 |
| 必填 | `use_tiled` | `BOOLEAN` | 布尔值 |
| 可选 | `attn_mask` | `MASK` | 遮罩 |
| 可选 | `optional_ipadapter` | `IPADAPTER` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `images` | `IMAGE` | 图像批次 |
| 输出 3 | `masks` | `MASK` | 遮罩 |
| 输出 4 | `ipadapter` | `IPADAPTER` | — |

<a name="node-8"></a>

### Easy Apply IPAdapter (Advanced)

工作流标识 `easy ipadapterApplyADV`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply IPAdapter (Advanced)"]
    A["model · MODEL<br/>image · IMAGE<br/>preset · COMBO<br/>lora_strength · FLOAT<br/>另有 12 项"] -->|必填| N
    B["image_negative · IMAGE<br/>attn_mask · MASK<br/>clip_vision · CLIP_VISION<br/>optional_ipadapter · IPADAPTER<br/>另有 1 项"] -->|可选| N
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
| 可选 | `layer_weights` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `images` | `IMAGE` | 图像批次 |
| 输出 3 | `masks` | `MASK` | 遮罩 |
| 输出 4 | `ipadapter` | `IPADAPTER` | — |

<a name="node-9"></a>

### Easy Apply IPAdapter (Embeds)

工作流标识 `easy ipadapterApplyEmbeds`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply IPAdapter (Embeds)"]
    A["model · MODEL<br/>clip_vision · CLIP_VISION<br/>ipadapter · IPADAPTER<br/>pos_embed · EMBEDS<br/>另有 5 项"] -->|必填| N
    B["neg_embed · EMBEDS<br/>attn_mask · MASK"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>ipadapter · IPADAPTER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip_vision` | `CLIP_VISION` | — |
| 必填 | `ipadapter` | `IPADAPTER` | — |
| 必填 | `pos_embed` | `EMBEDS` | — |
| 必填 | `weight` | `FLOAT` | -1 ～ 3 |
| 必填 | `weight_type` | `COMBO` | 下拉选项 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `embeds_scaling` | `COMBO` | 下拉选项 |
| 可选 | `neg_embed` | `EMBEDS` | — |
| 可选 | `attn_mask` | `MASK` | 遮罩 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `ipadapter` | `IPADAPTER` | — |

<a name="node-10"></a>

### Easy Apply IPAdapter (Encoder)

工作流标识 `easy ipadapterApplyEncoder`　·　菜单 `EasyUse/Adapter`

```mermaid
flowchart LR
    N["Easy Apply IPAdapter (Encoder)"]
    A["model · MODEL<br/>clip_vision · CLIP_VISION<br/>image1 · IMAGE<br/>preset · COMBO<br/>另有 1 项"] -->|必填| N
    B["image2 · IMAGE<br/>image3 · IMAGE<br/>image4 · IMAGE<br/>mask1 · MASK<br/>另有 11 项"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>clip_vision · CLIP_VISION<br/>ipadapter · IPADAPTER<br/>pos_embed · EMBEDS<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip_vision` | `CLIP_VISION` | — |
| 必填 | `image1` | `IMAGE` | 图像批次 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `num_embeds` | `INT` | 1 ～ 4 |
| 可选 | `image2` | `IMAGE` | 图像批次 |
| 可选 | `image3` | `IMAGE` | 图像批次 |
| 可选 | `image4` | `IMAGE` | 图像批次 |
| 可选 | `mask1` | `MASK` | 遮罩 |
| 可选 | `weight1` | `FLOAT` | -1 ～ 3 |
| 可选 | `mask2` | `MASK` | 遮罩 |
| 可选 | `weight2` | `FLOAT` | -1 ～ 3 |
| 可选 | `mask3` | `MASK` | 遮罩 |
| 可选 | `weight3` | `FLOAT` | -1 ～ 3 |
| 可选 | `mask4` | `MASK` | 遮罩 |
| 可选 | `weight4` | `FLOAT` | -1 ～ 3 |
| 可选 | `combine_method` | `COMBO` | 下拉选项 |
| 可选 | `optional_ipadapter` | `IPADAPTER` | — |
| 可选 | `pos_embeds` | `EMBEDS` | — |
| 可选 | `neg_embeds` | `EMBEDS` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip_vision` | `CLIP_VISION` | — |
| 输出 3 | `ipadapter` | `IPADAPTER` | — |
| 输出 4 | `pos_embed` | `EMBEDS` | — |
| 输出 5 | `neg_embed` | `EMBEDS` | — |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
