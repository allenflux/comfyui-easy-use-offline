# Easy Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [EasyLoader (Comfy)](#node-71) | `easy comfyLoader` | 12 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Flux)](#node-72) | `easy fluxLoader` | 10 / 5 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Full)](#node-73) | `easy fullLoader` | 17 / 6 | `PIPE_LINE` · `MODEL` · `VAE` … |
| [EasyLoader (HunyuanDiT)](#node-74) | `easy hunyuanDiTLoader` | 11 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Kolors)](#node-75) | `easy kolorsLoader` | 12 / 4 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Mochi)](#node-76) | `easy mochiLoader` | 9 / 3 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (PixArt)](#node-77) | `easy pixArtLoader` | 17 / 1 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (SV3D)](#node-78) | `easy sv3dLoader` | 8 / 1 | `PIPE_LINE` · `MODEL` · `STRING` |
| [EasyLoader (SVD)](#node-79) | `easy svdLoader` | 11 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Zero123)](#node-80) | `easy zero123Loader` | 8 / 0 | `PIPE_LINE` · `MODEL` · `VAE` |

<a name="node-71"></a>

### EasyLoader (Comfy)

工作流标识 `easy comfyLoader`　·　菜单 `EasyUse/Loaders`

![EasyLoader (Comfy) · 接线图](art/node-071.svg)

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
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

<a name="node-72"></a>

### EasyLoader (Flux)

工作流标识 `easy fluxLoader`　·　菜单 `EasyUse/Loaders`

![EasyLoader (Flux) · 接线图](art/node-072.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `lora_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `empty_latent_width` | `INT` | 64 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 64 ～ 16384 |
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 可选 | `model_override` | `MODEL` | 扩散模型 |
| 可选 | `clip_override` | `CLIP` | 文本编码器 |
| 可选 | `vae_override` | `VAE` | 图像编解码器 |
| 可选 | `optional_lora_stack` | `LORA_STACK` | — |
| 可选 | `optional_controlnet_stack` | `CONTROL_NET_STACK` | — |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

<a name="node-73"></a>

### EasyLoader (Full)

工作流标识 `easy fullLoader`　·　菜单 `EasyUse/Loaders`

![EasyLoader (Full) · 接线图](art/node-073.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `config_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `clip_skip` | `INT` | -24 ～ 0 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `lora_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `empty_latent_width` | `INT` | 64 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 64 ～ 16384 |
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `positive_token_normalization` | `COMBO` | 下拉选项 |
| 必填 | `positive_weight_interpretation` | `COMBO` | 下拉选项 |
| 必填 | `negative` | `STRING` | 文本 |
| 必填 | `negative_token_normalization` | `COMBO` | 下拉选项 |
| 必填 | `negative_weight_interpretation` | `COMBO` | 下拉选项 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 可选 | `model_override` | `MODEL` | 扩散模型 |
| 可选 | `clip_override` | `CLIP` | 文本编码器 |
| 可选 | `vae_override` | `VAE` | 图像编解码器 |
| 可选 | `optional_lora_stack` | `LORA_STACK` | — |
| 可选 | `optional_controlnet_stack` | `CONTROL_NET_STACK` | — |
| 可选 | `a1111_prompt_style` | `BOOLEAN` | 布尔值 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |
| 输出 4 | `clip` | `CLIP` | 文本编码器 |
| 输出 5 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 6 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 7 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-74"></a>

### EasyLoader (HunyuanDiT)

工作流标识 `easy hunyuanDiTLoader`　·　菜单 `EasyUse/Loaders`

![EasyLoader (HunyuanDiT) · 接线图](art/node-074.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `lora_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `empty_latent_width` | `INT` | 64 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 64 ～ 16384 |
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `negative` | `STRING` | 文本 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 可选 | `optional_lora_stack` | `LORA_STACK` | — |
| 可选 | `optional_controlnet_stack` | `CONTROL_NET_STACK` | — |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

<a name="node-75"></a>

### EasyLoader (Kolors)

工作流标识 `easy kolorsLoader`　·　菜单 `EasyUse/Loaders`

![EasyLoader (Kolors) · 接线图](art/node-075.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `unet_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `chatglm3_name` | `COMBO` | 下拉选项 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `lora_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_clip_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `empty_latent_width` | `INT` | 64 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 64 ～ 16384 |
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `negative` | `STRING` | 文本 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 可选 | `model_override` | `MODEL` | 扩散模型 |
| 可选 | `vae_override` | `VAE` | 图像编解码器 |
| 可选 | `optional_lora_stack` | `LORA_STACK` | — |
| 可选 | `auto_clean_gpu` | `BOOLEAN` | 布尔值 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

<a name="node-76"></a>

### EasyLoader (Mochi)

工作流标识 `easy mochiLoader`　·　菜单 `EasyUse/Loaders`

![EasyLoader (Mochi) · 接线图](art/node-076.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `negative` | `STRING` | 文本 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `empty_latent_width` | `INT` | 64 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 64 ～ 16384 |
| 必填 | `length` | `INT` | 7 ～ 16384 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 可选 | `model_override` | `MODEL` | 扩散模型 |
| 可选 | `clip_override` | `CLIP` | 文本编码器 |
| 可选 | `vae_override` | `VAE` | 图像编解码器 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

<a name="node-77"></a>

### EasyLoader (PixArt)

工作流标识 `easy pixArtLoader`　·　菜单 `EasyUse/Loaders`

![EasyLoader (PixArt) · 接线图](art/node-077.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `t5_type` | `COMBO` | 下拉选项 |
| 必填 | `clip_name` | `COMBO` | 下拉选项 |
| 必填 | `padding` | `INT` | 1 ～ 300 |
| 必填 | `t5_name` | `COMBO` | 下拉选项 |
| 必填 | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| 必填 | `dtype` | `COMBO` | 下拉选项 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `lora_model_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `ratio` | `COMBO` | 下拉选项 |
| 必填 | `empty_latent_width` | `INT` | 64 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 64 ～ 16384 |
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `negative` | `STRING` | 文本 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 可选 | `optional_lora_stack` | `LORA_STACK` | — |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

<a name="node-78"></a>

### EasyLoader (SV3D)

工作流标识 `easy sv3dLoader`　·　菜单 `EasyUse/Loaders`

![EasyLoader (SV3D) · 接线图](art/node-078.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `init_image` | `IMAGE` | 图像批次 |
| 必填 | `empty_latent_width` | `INT` | 16 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 16 ～ 16384 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `interp_easing` | `COMBO` | 下拉选项 |
| 必填 | `easing_mode` | `COMBO` | 下拉选项 |
| 可选 | `scheduler` | `STRING` | 文本 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `interp_log` | `STRING` | 文本 |

<a name="node-79"></a>

### EasyLoader (SVD)

工作流标识 `easy svdLoader`　·　菜单 `EasyUse/Loaders`

![EasyLoader (SVD) · 接线图](art/node-079.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `clip_name` | `COMBO` | 下拉选项 |
| 必填 | `init_image` | `IMAGE` | 图像批次 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `empty_latent_width` | `INT` | 16 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 16 ～ 16384 |
| 必填 | `video_frames` | `INT` | 1 ～ 4096 |
| 必填 | `motion_bucket_id` | `INT` | 1 ～ 1023 |
| 必填 | `fps` | `INT` | 1 ～ 1024 |
| 必填 | `augmentation_level` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `optional_positive` | `STRING` | 文本 |
| 可选 | `optional_negative` | `STRING` | 文本 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

<a name="node-80"></a>

### EasyLoader (Zero123)

工作流标识 `easy zero123Loader`　·　菜单 `EasyUse/Loaders`

![EasyLoader (Zero123) · 接线图](art/node-080.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `init_image` | `IMAGE` | 图像批次 |
| 必填 | `empty_latent_width` | `INT` | 16 ～ 16384 |
| 必填 | `empty_latent_height` | `INT` | 16 ～ 16384 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 必填 | `elevation` | `FLOAT` | -180.0 ～ 180.0 |
| 必填 | `azimuth` | `FLOAT` | -180.0 ～ 180.0 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
