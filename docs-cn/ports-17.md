# Easy Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [easy wildcardsMatrix](#node-161) | `easy wildcardsMatrix` | 4 / 1 | `STRING` · `INT` |
| [EasyCascadeKsampler](#node-162) | `easy cascadeKSampler` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyCascadeKsampler (Full)](#node-163) | `easy fullCascadeKSampler` | 12 / 3 | `PIPE_LINE` · `MODEL` · `LATENT` |
| [EasyKSampler](#node-164) | `easy kSampler` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyKSampler (Custom)](#node-165) | `easy kSamplerCustom` | 4 / 1 | `PIPE_LINE` · `LATENT` · `IMAGE` |
| [EasyKsampler (Downscale Unet)](#node-166) | `easy kSamplerDownscaleUnet` | 12 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyKSampler (Full)](#node-167) | `easy fullkSampler` | 9 / 9 | `PIPE_LINE` · `IMAGE` · `MODEL` … |
| [EasyKSampler (Inpainting)](#node-168) | `easy kSamplerInpainting` | 6 / 2 | `PIPE_LINE` · `IMAGE` · `VAE` |
| [EasyKSampler (LayerDiffuse)](#node-169) | `easy kSamplerLayerDiffusion` | 4 / 1 | `PIPE_LINE` · `IMAGE` · `MASK` |
| [EasyKSampler (SDTurbo)](#node-170) | `easy kSamplerSDTurbo` | 4 / 1 | `PIPE_LINE` · `IMAGE` |

<a name="node-161"></a>

### easy wildcardsMatrix

工作流标识 `easy wildcardsMatrix`　·　菜单 `EasyUse/Prompt`

![easy wildcardsMatrix · 接线图](art/node-161.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `Select to add LoRA` | `COMBO` | 下拉选项 |
| 必填 | `Select to add Wildcard` | `COMBO` | 下拉选项 |
| 必填 | `offset` | `INT` | 整数 |
| 可选 | `output_limit` | `INT` | 整数 |
| 输出 1 | `populated_text` | `STRING` | 列表 |
| 输出 2 | `total` | `INT` | 整数 |
| 输出 3 | `factors` | `INT` | 列表 |

<a name="node-162"></a>

### EasyCascadeKsampler

工作流标识 `easy cascadeKSampler`　·　菜单 `EasyUse/Sampler`

![EasyCascadeKsampler · 接线图](art/node-162.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `model_c` | `MODEL` | 扩散模型 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-163"></a>

### EasyCascadeKsampler (Full)

工作流标识 `easy fullCascadeKSampler`　·　菜单 `EasyUse/Sampler`

![EasyCascadeKsampler (Full) · 接线图](art/node-163.svg)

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
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `image_to_latent_c` | `IMAGE` | 图像批次 |
| 可选 | `latent_c` | `LATENT` | 潜空间样本 |
| 可选 | `model_c` | `MODEL` | 扩散模型 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model_b` | `MODEL` | 扩散模型 |
| 输出 3 | `latent_b` | `LATENT` | 潜空间样本 |

可作为工作流执行终点。

<a name="node-164"></a>

### EasyKSampler

工作流标识 `easy kSampler`　·　菜单 `EasyUse/Sampler`

![EasyKSampler · 接线图](art/node-164.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-165"></a>

### EasyKSampler (Custom)

工作流标识 `easy kSamplerCustom`　·　菜单 `EasyUse/Sampler`

![EasyKSampler (Custom) · 接线图](art/node-165.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `output` | `LATENT` | 潜空间样本 |
| 输出 3 | `denoised_output` | `LATENT` | 潜空间样本 |
| 输出 4 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-166"></a>

### EasyKsampler (Downscale Unet)

工作流标识 `easy kSamplerDownscaleUnet`　·　菜单 `EasyUse/Sampler`

![EasyKsampler (Downscale Unet) · 接线图](art/node-166.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `downscale_mode` | `COMBO` | 下拉选项 |
| 必填 | `block_number` | `INT` | 1 ～ 32 |
| 必填 | `downscale_factor` | `FLOAT` | 0.1 ～ 9.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `downscale_after_skip` | `BOOLEAN` | 布尔值 |
| 必填 | `downscale_method` | `COMBO` | 下拉选项 |
| 必填 | `upscale_method` | `COMBO` | `bicubic` / `nearest-exact` / `bilinear` / `area` / `bislerp` |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-167"></a>

### EasyKSampler (Full)

工作流标识 `easy fullkSampler`　·　菜单 `EasyUse/Sampler`

![EasyKSampler (Full) · 接线图](art/node-167.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `seed` | `INT` | 整数 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `xyPlot` | `XYPLOT` | — |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `image` | `IMAGE` | 图像批次 |
| 输出 3 | `model` | `MODEL` | 扩散模型 |
| 输出 4 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 5 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 6 | `latent` | `LATENT` | 潜空间样本 |
| 输出 7 | `vae` | `VAE` | 图像编解码器 |
| 输出 8 | `clip` | `CLIP` | 文本编码器 |
| 输出 9 | `seed` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-168"></a>

### EasyKSampler (Inpainting)

工作流标识 `easy kSamplerInpainting`　·　菜单 `EasyUse/Sampler`

![EasyKSampler (Inpainting) · 接线图](art/node-168.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `grow_mask_by` | `INT` | 0 ～ 64 |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 必填 | `additional` | `COMBO` | 下拉选项 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `image` | `IMAGE` | 图像批次 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

可作为工作流执行终点。

<a name="node-169"></a>

### EasyKSampler (LayerDiffuse)

工作流标识 `easy kSamplerLayerDiffusion`　·　菜单 `EasyUse/Sampler`

![EasyKSampler (LayerDiffuse) · 接线图](art/node-169.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `final_image` | `IMAGE` | 图像批次 |
| 输出 3 | `original_image` | `IMAGE` | 图像批次 |
| 输出 4 | `alpha` | `MASK` | 列表 |

可作为工作流执行终点。

<a name="node-170"></a>

### EasyKSampler (SDTurbo)

工作流标识 `easy kSamplerSDTurbo`　·　菜单 `EasyUse/Sampler`

![EasyKSampler (SDTurbo) · 接线图](art/node-170.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)
