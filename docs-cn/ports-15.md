# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [PreSampling (Advanced)](#node-141) | `easy preSamplingAdvanced` | 10 / 2 | `PIPE_LINE` |
| [PreSampling (Cascade)](#node-142) | `easy preSamplingCascade` | 9 / 2 | `PIPE_LINE` |
| [PreSampling (Custom)](#node-143) | `easy preSamplingCustom` | 18 / 4 | `PIPE_LINE` |
| [PreSampling (DynamicCFG)](#node-144) | `easy preSamplingDynamicCFG` | 9 / 2 | `PIPE_LINE` |
| [PreSampling (LayerDiffuse ADDTL)](#node-145) | `easy preSamplingLayerDiffusionADDTL` | 4 / 3 | `PIPE_LINE` |
| [PreSampling (LayerDiffuse)](#node-146) | `easy preSamplingLayerDiffusion` | 9 / 3 | `PIPE_LINE` |
| [PreSampling (NoiseIn)](#node-147) | `easy preSamplingNoiseIn` | 8 / 2 | `PIPE_LINE` |
| [PreSampling (SDTurbo)](#node-148) | `easy preSamplingSdTurbo` | 14 / 0 | `PIPE_LINE` |
| [easy multiAngle](#node-149) | `easy multiAngle` | 0 / 1 | `STRING` · `EASY_MULTI_ANGLE` |
| [easy negative](#node-150) | `easy negative` | 1 / 0 | `STRING` |

<a name="node-141"></a>

### PreSampling (Advanced)

工作流标识 `easy preSamplingAdvanced`　·　菜单 `EasyUse/PreSampling`

```mermaid
flowchart LR
    N["PreSampling (Advanced)"]
    A["pipe · PIPE_LINE<br/>steps · INT<br/>cfg · FLOAT<br/>sampler_name · COMBO<br/>另有 6 项"] -->|必填| N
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
| 必填 | `start_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `add_noise` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `return_with_leftover_noise` | `COMBO` | 下拉选项 |
| 可选 | `image_to_latent` | `IMAGE` | 图像批次 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-142"></a>

### PreSampling (Cascade)

工作流标识 `easy preSamplingCascade`　·　菜单 `EasyUse/PreSampling`

```mermaid
flowchart LR
    N["PreSampling (Cascade)"]
    A["pipe · PIPE_LINE<br/>encode_vae_name · COMBO<br/>decode_vae_name · COMBO<br/>steps · INT<br/>另有 5 项"] -->|必填| N
    B["image_to_latent_c · IMAGE<br/>latent_c · LATENT"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `encode_vae_name` | `COMBO` | 下拉选项 |
| 必填 | `decode_vae_name` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `image_to_latent_c` | `IMAGE` | 图像批次 |
| 可选 | `latent_c` | `LATENT` | 潜空间样本 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-143"></a>

### PreSampling (Custom)

工作流标识 `easy preSamplingCustom`　·　菜单 `EasyUse/PreSampling`

```mermaid
flowchart LR
    N["PreSampling (Custom)"]
    A["pipe · PIPE_LINE<br/>guider · COMBO<br/>cfg · FLOAT<br/>cfg_negative · FLOAT<br/>另有 14 项"] -->|必填| N
    B["image_to_latent · IMAGE<br/>latent · LATENT<br/>optional_sampler · SAMPLER<br/>optional_sigmas · SIGMAS"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `guider` | `COMBO` | 下拉选项 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `cfg_negative` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `coeff` | `FLOAT` | 0.8 ～ 1.5 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `sigma_max` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `sigma_min` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `rho` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `beta_d` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `beta_min` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `eps_s` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `flip_sigmas` | `BOOLEAN` | 布尔值 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `add_noise` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `image_to_latent` | `IMAGE` | 图像批次 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `optional_sampler` | `SAMPLER` | 采样器 |
| 可选 | `optional_sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-144"></a>

### PreSampling (DynamicCFG)

工作流标识 `easy preSamplingDynamicCFG`　·　菜单 `EasyUse/PreSampling`

```mermaid
flowchart LR
    N["PreSampling (DynamicCFG)"]
    A["pipe · PIPE_LINE<br/>steps · INT<br/>cfg · FLOAT<br/>cfg_mode · COMBO<br/>另有 5 项"] -->|必填| N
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
| 必填 | `cfg_mode` | `COMBO` | 下拉选项 |
| 必填 | `cfg_scale_min` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `image_to_latent` | `IMAGE` | 图像批次 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-145"></a>

### PreSampling (LayerDiffuse ADDTL)

工作流标识 `easy preSamplingLayerDiffusionADDTL`　·　菜单 `EasyUse/PreSampling`

```mermaid
flowchart LR
    N["PreSampling (LayerDiffuse ADDTL)"]
    A["pipe · PIPE_LINE<br/>foreground_prompt · STRING<br/>background_prompt · STRING<br/>blended_prompt · STRING"] -->|必填| N
    B["optional_fg_cond · CONDITIONING<br/>optional_bg_cond · CONDITIONING<br/>optional_blended_cond · CONDITIONING"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `foreground_prompt` | `STRING` | 文本 |
| 必填 | `background_prompt` | `STRING` | 文本 |
| 必填 | `blended_prompt` | `STRING` | 文本 |
| 可选 | `optional_fg_cond` | `CONDITIONING` | 条件数据 |
| 可选 | `optional_bg_cond` | `CONDITIONING` | 条件数据 |
| 可选 | `optional_blended_cond` | `CONDITIONING` | 条件数据 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-146"></a>

### PreSampling (LayerDiffuse)

工作流标识 `easy preSamplingLayerDiffusion`　·　菜单 `EasyUse/PreSampling`

```mermaid
flowchart LR
    N["PreSampling (LayerDiffuse)"]
    A["pipe · PIPE_LINE<br/>method · COMBO<br/>weight · FLOAT<br/>steps · INT<br/>另有 5 项"] -->|必填| N
    B["image · IMAGE<br/>blended_image · IMAGE<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `method` | `COMBO` | `Attention Injection` / `Conv Injection` / `Everything` / `Foreground` / `Background` |
| 必填 | `weight` | `FLOAT` | -1 ～ 3 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `blended_image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-147"></a>

### PreSampling (NoiseIn)

工作流标识 `easy preSamplingNoiseIn`　·　菜单 `EasyUse/PreSampling`

```mermaid
flowchart LR
    N["PreSampling (NoiseIn)"]
    A["pipe · PIPE_LINE<br/>factor · FLOAT<br/>steps · INT<br/>cfg · FLOAT<br/>另有 4 项"] -->|必填| N
    B["optional_noise_seed · INT<br/>optional_latent · LATENT"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `optional_noise_seed` | `INT` | 接线输入 |
| 可选 | `optional_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-148"></a>

### PreSampling (SDTurbo)

工作流标识 `easy preSamplingSdTurbo`　·　菜单 `EasyUse/PreSampling`

```mermaid
flowchart LR
    N["PreSampling (SDTurbo)"]
    A["pipe · PIPE_LINE<br/>steps · INT<br/>cfg · FLOAT<br/>sampler_name · COMBO<br/>另有 10 项"] -->|必填| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `steps` | `INT` | 1 ～ 10 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `eta` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `s_noise` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `upscale_ratio` | `FLOAT` | 0.0 ～ 16.0 |
| 必填 | `start_step` | `INT` | 0 ～ 1000 |
| 必填 | `end_step` | `INT` | 0 ～ 1000 |
| 必填 | `upscale_n_step` | `INT` | 0 ～ 1000 |
| 必填 | `unsharp_kernel_size` | `INT` | 1 ～ 21 |
| 必填 | `unsharp_sigma` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `unsharp_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-149"></a>

### easy multiAngle

工作流标识 `easy multiAngle`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy multiAngle"]
    B["multi_angle · EASY_MULTI_ANGLE"] -->|可选| N
    N -->|输出| Z["prompt · STRING<br/>params · EASY_MULTI_ANGLE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `multi_angle` | `EASY_MULTI_ANGLE` | — |
| 输出 1 | `prompt` | `STRING` | 列表 |
| 输出 2 | `params` | `EASY_MULTI_ANGLE` | — |

<a name="node-150"></a>

### easy negative

工作流标识 `easy negative`　·　菜单 `EasyUse/Prompt`

```mermaid
flowchart LR
    N["easy negative"]
    A["negative · STRING"] -->|必填| N
    N -->|输出| Z["negative · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `negative` | `STRING` | 文本 |
| 输出 1 | `negative` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)
