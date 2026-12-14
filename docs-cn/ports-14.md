# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Pipe -&gt; BasicPipe](#node-131) | `easy pipeToBasicPipe` | 1 / 0 | `BASIC_PIPE` |
| [Pipe Batch Index](#node-132) | `easy pipeBatchIndex` | 3 / 0 | `PIPE_LINE` |
| [Pipe Edit](#node-133) | `easy pipeEdit` | 14 / 8 | `PIPE_LINE` · `MODEL` · `CONDITIONING` … |
| [Pipe Edit Prompt](#node-134) | `easy pipeEditPrompt` | 3 / 0 | `PIPE_LINE` |
| [Pipe In](#node-135) | `easy pipeIn` | 0 / 9 | `PIPE_LINE` |
| [Pipe Out](#node-136) | `easy pipeOut` | 1 / 0 | `PIPE_LINE` · `MODEL` · `CONDITIONING` … |
| [XY Plot](#node-137) | `easy XYPlot` | 7 / 1 | `PIPE_LINE` |
| [XY Plot Advanced](#node-138) | `easy XYPlotAdvanced` | 4 / 3 | `PIPE_LINE` |
| [DynamicThresholdingFull](#node-139) | `dynamicThresholdingFull` | 12 / 0 | `MODEL` |
| [PreSampling](#node-140) | `easy preSampling` | 7 / 2 | `PIPE_LINE` |

<a name="node-131"></a>

### Pipe -&gt; BasicPipe

工作流标识 `easy pipeToBasicPipe`　·　菜单 `EasyUse/Pipe`

```mermaid
flowchart LR
    N["Pipe -  BasicPipe"]
    A["pipe · PIPE_LINE"] -->|必填| N
    N -->|输出| Z["basic_pipe · BASIC_PIPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 输出 1 | `basic_pipe` | `BASIC_PIPE` | — |

<a name="node-132"></a>

### Pipe Batch Index

工作流标识 `easy pipeBatchIndex`　·　菜单 `EasyUse/Pipe`

```mermaid
flowchart LR
    N["Pipe Batch Index"]
    A["pipe · PIPE_LINE<br/>batch_index · INT<br/>length · INT"] -->|必填| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `batch_index` | `INT` | 0 ～ 63 |
| 必填 | `length` | `INT` | 1 ～ 64 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-133"></a>

### Pipe Edit

工作流标识 `easy pipeEdit`　·　菜单 `EasyUse/Pipe`

```mermaid
flowchart LR
    N["Pipe Edit"]
    A["clip_skip · INT<br/>optional_positive · STRING<br/>positive_token_normalization · COMBO<br/>positive_weight_interpretation · COMBO<br/>另有 10 项"] -->|必填| N
    B["pipe · PIPE_LINE<br/>model · MODEL<br/>pos · CONDITIONING<br/>neg · CONDITIONING<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>model · MODEL<br/>pos · CONDITIONING<br/>neg · CONDITIONING<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_skip` | `INT` | -24 ～ 0 |
| 必填 | `optional_positive` | `STRING` | 文本 |
| 必填 | `positive_token_normalization` | `COMBO` | 下拉选项 |
| 必填 | `positive_weight_interpretation` | `COMBO` | 下拉选项 |
| 必填 | `optional_negative` | `STRING` | 文本 |
| 必填 | `negative_token_normalization` | `COMBO` | 下拉选项 |
| 必填 | `negative_weight_interpretation` | `COMBO` | 下拉选项 |
| 必填 | `a1111_prompt_style` | `BOOLEAN` | 布尔值 |
| 必填 | `conditioning_mode` | `COMBO` | 下拉选项 |
| 必填 | `average_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `old_cond_start` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `old_cond_end` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `new_cond_start` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `new_cond_end` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `pipe` | `PIPE_LINE` | — |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `pos` | `CONDITIONING` | 条件数据 |
| 可选 | `neg` | `CONDITIONING` | 条件数据 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `pos` | `CONDITIONING` | 条件数据 |
| 输出 4 | `neg` | `CONDITIONING` | 条件数据 |
| 输出 5 | `latent` | `LATENT` | 潜空间样本 |
| 输出 6 | `vae` | `VAE` | 图像编解码器 |
| 输出 7 | `clip` | `CLIP` | 文本编码器 |
| 输出 8 | `image` | `IMAGE` | 图像批次 |

<a name="node-134"></a>

### Pipe Edit Prompt

工作流标识 `easy pipeEditPrompt`　·　菜单 `EasyUse/Pipe`

```mermaid
flowchart LR
    N["Pipe Edit Prompt"]
    A["pipe · PIPE_LINE<br/>positive · STRING<br/>negative · STRING"] -->|必填| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `negative` | `STRING` | 文本 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-135"></a>

### Pipe In

工作流标识 `easy pipeIn`　·　菜单 `EasyUse/Pipe`

```mermaid
flowchart LR
    N["Pipe In"]
    B["pipe · PIPE_LINE<br/>model · MODEL<br/>pos · CONDITIONING<br/>neg · CONDITIONING<br/>另有 5 项"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `pipe` | `PIPE_LINE` | — |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `pos` | `CONDITIONING` | 条件数据 |
| 可选 | `neg` | `CONDITIONING` | 条件数据 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `xyPlot` | `XYPLOT` | — |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-136"></a>

### Pipe Out

工作流标识 `easy pipeOut`　·　菜单 `EasyUse/Pipe`

```mermaid
flowchart LR
    N["Pipe Out"]
    A["pipe · PIPE_LINE"] -->|必填| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>model · MODEL<br/>pos · CONDITIONING<br/>neg · CONDITIONING<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `pos` | `CONDITIONING` | 条件数据 |
| 输出 4 | `neg` | `CONDITIONING` | 条件数据 |
| 输出 5 | `latent` | `LATENT` | 潜空间样本 |
| 输出 6 | `vae` | `VAE` | 图像编解码器 |
| 输出 7 | `clip` | `CLIP` | 文本编码器 |
| 输出 8 | `image` | `IMAGE` | 图像批次 |
| 输出 9 | `seed` | `INT` | 整数 |

<a name="node-137"></a>

### XY Plot

工作流标识 `easy XYPlot`　·　菜单 `EasyUse/Pipe`

```mermaid
flowchart LR
    N["XY Plot"]
    A["grid_spacing · INT<br/>output_individuals · COMBO<br/>flip_xy · COMBO<br/>x_axis · COMBO<br/>另有 3 项"] -->|必填| N
    B["pipe · PIPE_LINE"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `grid_spacing` | `INT` | 0 ～ 500 |
| 必填 | `output_individuals` | `COMBO` | 下拉选项 |
| 必填 | `flip_xy` | `COMBO` | 下拉选项 |
| 必填 | `x_axis` | `COMBO` | 下拉选项 |
| 必填 | `x_values` | `STRING` | 文本 |
| 必填 | `y_axis` | `COMBO` | 下拉选项 |
| 必填 | `y_values` | `STRING` | 文本 |
| 可选 | `pipe` | `PIPE_LINE` | — |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-138"></a>

### XY Plot Advanced

工作流标识 `easy XYPlotAdvanced`　·　菜单 `EasyUse/Pipe`

```mermaid
flowchart LR
    N["XY Plot Advanced"]
    A["pipe · PIPE_LINE<br/>grid_spacing · INT<br/>output_individuals · COMBO<br/>flip_xy · COMBO"] -->|必填| N
    B["X · X_Y<br/>Y · X_Y<br/>font · COMBO"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `grid_spacing` | `INT` | 0 ～ 500 |
| 必填 | `output_individuals` | `COMBO` | 下拉选项 |
| 必填 | `flip_xy` | `COMBO` | 下拉选项 |
| 可选 | `X` | `X_Y` | — |
| 可选 | `Y` | `X_Y` | — |
| 可选 | `font` | `COMBO` | 下拉选项 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-139"></a>

### DynamicThresholdingFull

工作流标识 `dynamicThresholdingFull`　·　菜单 `EasyUse/PreSampling`

```mermaid
flowchart LR
    N["DynamicThresholdingFull"]
    A["model · MODEL<br/>mimic_scale · FLOAT<br/>threshold_percentile · FLOAT<br/>mimic_mode · COMBO<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `mimic_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `threshold_percentile` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `mimic_mode` | `COMBO` | 下拉选项 |
| 必填 | `mimic_scale_min` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `cfg_mode` | `COMBO` | 下拉选项 |
| 必填 | `cfg_scale_min` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sched_val` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `separate_feature_channels` | `COMBO` | 下拉选项 |
| 必填 | `scaling_startpoint` | `COMBO` | 下拉选项 |
| 必填 | `variability_measure` | `COMBO` | 下拉选项 |
| 必填 | `interpolate_phi` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-140"></a>

### PreSampling

工作流标识 `easy preSampling`　·　菜单 `EasyUse/PreSampling`

```mermaid
flowchart LR
    N["PreSampling"]
    A["pipe · PIPE_LINE<br/>steps · INT<br/>cfg · FLOAT<br/>sampler_name · COMBO<br/>另有 3 项"] -->|必填| N
    B["image_to_latent · IMAGE<br/>latent · LATENT"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `image_to_latent` | `IMAGE` | 图像批次 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
