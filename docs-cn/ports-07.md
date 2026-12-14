# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Easy Apply Inpaint](#node-61) | `easy applyInpaint` | 12 / 1 | `PIPE_LINE` |
| [Easy Apply PowerPaint](#node-62) | `easy applyPowerPaint` | 12 / 0 | `PIPE_LINE` |
| [EasyCascadeLoader](#node-63) | `easy cascadeLoader` | 14 / 1 | `PIPE_LINE` · `MODEL` · `LATENT` … |
| [EasyControlnet](#node-64) | `easy controlnetLoader` | 3 / 3 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnet (Advanced)](#node-65) | `easy controlnetLoaderADV` | 3 / 5 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnet++](#node-66) | `easy controlnetLoader++` | 3 / 6 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnetStack](#node-67) | `easy controlnetStack` | 3 / 19 | `CONTROL_NET_STACK` |
| [EasyDiffusionModelLoader](#node-68) | `easy diffusionModelLoader` | 9 / 3 | `PIPE_LINE` · `MODEL` · `VAE` … |
| [EasyLLLite](#node-69) | `easy LLLiteLoader` | 7 / 0 | `MODEL` |
| [EasyLoader (A1111)](#node-70) | `easy a1111Loader` | 12 / 3 | `PIPE_LINE` · `MODEL` · `VAE` |

<a name="node-61"></a>

### Easy Apply Inpaint

工作流标识 `easy applyInpaint`　·　菜单 `EasyUse/Inpaint`

```mermaid
flowchart LR
    N["Easy Apply Inpaint"]
    A["pipe · PIPE_LINE<br/>image · IMAGE<br/>mask · MASK<br/>inpaint_mode · COMBO<br/>另有 8 项"] -->|必填| N
    B["noise_mask · BOOLEAN"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `inpaint_mode` | `COMBO` | 下拉选项 |
| 必填 | `encode` | `COMBO` | 下拉选项 |
| 必填 | `grow_mask_by` | `INT` | 0 ～ 64 |
| 必填 | `dtype` | `COMBO` | `float16` / `bfloat16` / `float32` / `float64` |
| 必填 | `fitting` | `FLOAT` | 0.3 ～ 1.0 |
| 必填 | `function` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_at` | `INT` | 0 ～ 10000 |
| 必填 | `end_at` | `INT` | 0 ～ 10000 |
| 可选 | `noise_mask` | `BOOLEAN` | 布尔值 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-62"></a>

### Easy Apply PowerPaint

工作流标识 `easy applyPowerPaint`　·　菜单 `EasyUse/Inpaint`

```mermaid
flowchart LR
    N["Easy Apply PowerPaint"]
    A["pipe · PIPE_LINE<br/>image · IMAGE<br/>mask · MASK<br/>powerpaint_model · COMBO<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `powerpaint_model` | `COMBO` | 下拉选项 |
| 必填 | `powerpaint_clip` | `COMBO` | 下拉选项 |
| 必填 | `dtype` | `COMBO` | `float16` / `bfloat16` / `float32` / `float64` |
| 必填 | `fitting` | `FLOAT` | 0.3 ～ 1.0 |
| 必填 | `function` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_at` | `INT` | 0 ～ 10000 |
| 必填 | `end_at` | `INT` | 0 ～ 10000 |
| 必填 | `save_memory` | `COMBO` | 下拉选项 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-63"></a>

### EasyCascadeLoader

工作流标识 `easy cascadeLoader`　·　菜单 `EasyUse/Loaders`

```mermaid
flowchart LR
    N["EasyCascadeLoader"]
    A["stage_c · COMBO<br/>stage_b · COMBO<br/>stage_a · COMBO<br/>clip_name · COMBO<br/>另有 10 项"] -->|必填| N
    B["optional_lora_stack · LORA_STACK"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>model_c · MODEL<br/>latent_c · LATENT<br/>vae · VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `stage_c` | `COMBO` | 下拉选项 |
| 必填 | `stage_b` | `COMBO` | 下拉选项 |
| 必填 | `stage_a` | `COMBO` | 下拉选项 |
| 必填 | `clip_name` | `COMBO` | 下拉选项 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `lora_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `empty_latent_width` | `INT` | 16 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 16 ～ 16384 |
| 必填 | `compression` | `INT` | 32 ～ 64 |
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `negative` | `STRING` | 文本 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 可选 | `optional_lora_stack` | `LORA_STACK` | — |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model_c` | `MODEL` | 扩散模型 |
| 输出 3 | `latent_c` | `LATENT` | 潜空间样本 |
| 输出 4 | `vae` | `VAE` | 图像编解码器 |

<a name="node-64"></a>

### EasyControlnet

工作流标识 `easy controlnetLoader`　·　菜单 `EasyUse/Loaders`

```mermaid
flowchart LR
    N["EasyControlnet"]
    A["pipe · PIPE_LINE<br/>image · IMAGE<br/>control_net_name · COMBO"] -->|必填| N
    B["control_net · CONTROL_NET<br/>strength · FLOAT<br/>scale_soft_weights · FLOAT"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>positive · CONDITIONING<br/>negative · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `control_net_name` | `COMBO` | 下拉选项 |
| 可选 | `control_net` | `CONTROL_NET` | 控制网络 |
| 可选 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `scale_soft_weights` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |

<a name="node-65"></a>

### EasyControlnet (Advanced)

工作流标识 `easy controlnetLoaderADV`　·　菜单 `EasyUse/Loaders`

```mermaid
flowchart LR
    N["EasyControlnet (Advanced)"]
    A["pipe · PIPE_LINE<br/>image · IMAGE<br/>control_net_name · COMBO"] -->|必填| N
    B["control_net · CONTROL_NET<br/>strength · FLOAT<br/>start_percent · FLOAT<br/>end_percent · FLOAT<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>positive · CONDITIONING<br/>negative · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `control_net_name` | `COMBO` | 下拉选项 |
| 可选 | `control_net` | `CONTROL_NET` | 控制网络 |
| 可选 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `scale_soft_weights` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |

<a name="node-66"></a>

### EasyControlnet++

工作流标识 `easy controlnetLoader++`　·　菜单 `EasyUse/Loaders`

```mermaid
flowchart LR
    N["EasyControlnet++"]
    A["pipe · PIPE_LINE<br/>image · IMAGE<br/>control_net_name · COMBO"] -->|必填| N
    B["control_net · CONTROL_NET<br/>strength · FLOAT<br/>start_percent · FLOAT<br/>end_percent · FLOAT<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>positive · CONDITIONING<br/>negative · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `control_net_name` | `COMBO` | 下拉选项 |
| 可选 | `control_net` | `CONTROL_NET` | 控制网络 |
| 可选 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `scale_soft_weights` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `union_type` | `COMBO` | 下拉选项 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |

<a name="node-67"></a>

### EasyControlnetStack

工作流标识 `easy controlnetStack`　·　菜单 `EasyUse/Loaders`

```mermaid
flowchart LR
    N["EasyControlnetStack"]
    A["toggle · BOOLEAN<br/>mode · COMBO<br/>num_controlnet · INT"] -->|必填| N
    B["optional_controlnet_stack · CONTROL_NET_STACK<br/>controlnet_1 · COMBO<br/>controlnet_1_strength · FLOAT<br/>start_percent_1 · FLOAT<br/>另有 15 项"] -->|可选| N
    N -->|输出| Z["controlnet_stack · CONTROL_NET_STACK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `toggle` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | `simple` / `advanced` |
| 必填 | `num_controlnet` | `INT` | 1 ～ 3 |
| 可选 | `optional_controlnet_stack` | `CONTROL_NET_STACK` | — |
| 可选 | `controlnet_1` | `COMBO` | 下拉选项 |
| 可选 | `controlnet_1_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `start_percent_1` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `end_percent_1` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `scale_soft_weight_1` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `controlnet_2` | `COMBO` | 下拉选项 |
| 可选 | `controlnet_2_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `start_percent_2` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `end_percent_2` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `scale_soft_weight_2` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 可选 | `controlnet_3` | `COMBO` | 下拉选项 |
| 可选 | `controlnet_3_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `start_percent_3` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `end_percent_3` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `scale_soft_weight_3` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `image_3` | `IMAGE` | 图像批次 |
| 输出 1 | `controlnet_stack` | `CONTROL_NET_STACK` | — |

<a name="node-68"></a>

### EasyDiffusionModelLoader

工作流标识 `easy diffusionModelLoader`　·　菜单 `EasyUse/Loaders`

```mermaid
flowchart LR
    N["EasyDiffusionModelLoader"]
    A["model_name · COMBO<br/>vae_name · COMBO<br/>clip_name · COMBO<br/>resolution · COMBO<br/>另有 5 项"] -->|必填| N
    B["model_override · MODEL<br/>clip_override · CLIP<br/>vae_override · VAE"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>model · MODEL<br/>vae · VAE<br/>clip · CLIP<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `clip_name` | `COMBO` | 下拉选项 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `empty_latent_width` | `INT` | 64 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 64 ～ 16384 |
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `negative` | `STRING` | 文本 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 可选 | `model_override` | `MODEL` | 扩散模型 |
| 可选 | `clip_override` | `CLIP` | 文本编码器 |
| 可选 | `vae_override` | `VAE` | 图像编解码器 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |
| 输出 4 | `clip` | `CLIP` | 文本编码器 |
| 输出 5 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 6 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 7 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-69"></a>

### EasyLLLite

工作流标识 `easy LLLiteLoader`　·　菜单 `EasyUse/Loaders`

```mermaid
flowchart LR
    N["EasyLLLite"]
    A["model · MODEL<br/>model_name · COMBO<br/>cond_image · IMAGE<br/>strength · FLOAT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `cond_image` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `steps` | `INT` | 0 ～ 200 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 100.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-70"></a>

### EasyLoader (A1111)

工作流标识 `easy a1111Loader`　·　菜单 `EasyUse/Loaders`

```mermaid
flowchart LR
    N["EasyLoader (A1111)"]
    A["ckpt_name · COMBO<br/>vae_name · COMBO<br/>clip_skip · INT<br/>lora_name · COMBO<br/>另有 8 项"] -->|必填| N
    B["optional_lora_stack · LORA_STACK<br/>optional_controlnet_stack · CONTROL_NET_STACK<br/>a1111_prompt_style · BOOLEAN"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>model · MODEL<br/>vae · VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip` | `INT` | -24 ～ 0 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `lora_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `empty_latent_width` | `INT` | 64 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 64 ～ 16384 |
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `negative` | `STRING` | 文本 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 可选 | `optional_lora_stack` | `LORA_STACK` | — |
| 可选 | `optional_controlnet_stack` | `CONTROL_NET_STACK` | — |
| 可选 | `a1111_prompt_style` | `BOOLEAN` | 布尔值 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
