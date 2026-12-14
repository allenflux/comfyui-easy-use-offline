# Easy Use · 接线图册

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

![Easy Apply Inpaint · 接线图](art/node-061.svg)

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

![Easy Apply PowerPaint · 接线图](art/node-062.svg)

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

![EasyCascadeLoader · 接线图](art/node-063.svg)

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

![EasyControlnet · 接线图](art/node-064.svg)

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

![EasyControlnet (Advanced) · 接线图](art/node-065.svg)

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

![EasyControlnet++ · 接线图](art/node-066.svg)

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

![EasyControlnetStack · 接线图](art/node-067.svg)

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

![EasyDiffusionModelLoader · 接线图](art/node-068.svg)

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

![EasyLLLite · 接线图](art/node-069.svg)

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

![EasyLoader (A1111) · 接线图](art/node-070.svg)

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
