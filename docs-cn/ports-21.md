# Easy Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [InjectNoiseToLatent (🚫Deprecated)](#node-201) | `easy injectNoiseToLatent` | 3 / 7 | `LATENT` |
| [LatentCompositeMaskedWithCond (🚫Deprecated)](#node-202) | `easy latentCompositeMaskedWithCond` | 7 / 0 | `PIPE_LINE` · `LATENT` · `CONDITIONING` |
| [LatentNoisy (🚫Deprecated)](#node-203) | `easy latentNoisy` | 7 / 3 | `PIPE_LINE` · `LATENT` · `FLOAT` |
| [PoseEditor (🚫Deprecated)](#node-204) | `easy poseEditor` | 1 / 0 | 无输出端口 |
| [SaveImageLazy (🚫Deprecated)](#node-205) | `easy saveImageLazy` | 3 / 0 | `IMAGE` |
| [SaveTextLazy (🚫Deprecated)](#node-206) | `easy saveTextLazy` | 5 / 1 | `STRING` · `IMAGE` |
| [Show Spent Time (🚫Deprecated)](#node-207) | `easy showSpentTime` | 1 / 0 | 执行终点 |
| [ShowAnythingLazy (🚫Deprecated)](#node-208) | `easy showAnythingLazy` | 0 / 1 | `*` |
| [StableDiffusion3API (🚫Deprecated)](#node-209) | `easy stableDiffusion3API` | 6 / 1 | `IMAGE` |
| [Load Images For Loop](#node-210) | `easy loadImagesForLoop` | 1 / 4 | `FLOW_CONTROL` · `INT` · `IMAGE` … |

<a name="node-201"></a>

### InjectNoiseToLatent (🚫Deprecated)

工作流标识 `easy injectNoiseToLatent`　·　菜单 `EasyUse/🚫 Deprecated`

![InjectNoiseToLatent (🚫Deprecated) · 接线图](art/node-201.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `strength` | `FLOAT` | 0.0 ～ 200.0 |
| 必填 | `normalize` | `BOOLEAN` | 布尔值 |
| 必填 | `average` | `BOOLEAN` | 布尔值 |
| 可选 | `pipe_to_noise` | `PIPE_LINE` | — |
| 可选 | `image_to_latent` | `IMAGE` | 图像批次 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `noise` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `mix_randn_amount` | `FLOAT` | 0.0 ～ 1000.0 |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-202"></a>

### LatentCompositeMaskedWithCond (🚫Deprecated)

工作流标识 `easy latentCompositeMaskedWithCond`　·　菜单 `EasyUse/🚫 Deprecated`

![LatentCompositeMaskedWithCond (🚫Deprecated) · 接线图](art/node-202.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `text_combine` | `LIST` | — |
| 必填 | `source_latent` | `LATENT` | 潜空间样本 |
| 必填 | `source_mask` | `MASK` | 遮罩 |
| 必填 | `destination_mask` | `MASK` | 遮罩 |
| 必填 | `text_combine_mode` | `COMBO` | 下拉选项 |
| 必填 | `replace_text` | `STRING` | 文本 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `conditioning` | `CONDITIONING` | 列表 |

<a name="node-203"></a>

### LatentNoisy (🚫Deprecated)

工作流标识 `easy latentNoisy`　·　菜单 `EasyUse/🚫 Deprecated`

![LatentNoisy (🚫Deprecated) · 接线图](art/node-203.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 0 ～ 10000 |
| 必填 | `start_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_at_step` | `INT` | 1 ～ 10000 |
| 必填 | `source` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `pipe` | `PIPE_LINE` | — |
| 可选 | `optional_model` | `MODEL` | 扩散模型 |
| 可选 | `optional_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `sigma` | `FLOAT` | 浮点数 |

<a name="node-204"></a>

### PoseEditor (🚫Deprecated)

工作流标识 `easy poseEditor`　·　菜单 `EasyUse/🚫 Deprecated`

![PoseEditor (🚫Deprecated) · 接线图](art/node-204.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `STRING` | 文本 |

<a name="node-205"></a>

### SaveImageLazy (🚫Deprecated)

工作流标识 `easy saveImageLazy`　·　菜单 `EasyUse/🚫 Deprecated`

![SaveImageLazy (🚫Deprecated) · 接线图](art/node-205.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `save_metadata` | `BOOLEAN` | 布尔值 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-206"></a>

### SaveTextLazy (🚫Deprecated)

工作流标识 `easy saveTextLazy`　·　菜单 `EasyUse/🚫 Deprecated`

![SaveTextLazy (🚫Deprecated) · 接线图](art/node-206.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `output_file_path` | `STRING` | 文本 |
| 必填 | `file_name` | `STRING` | 文本 |
| 必填 | `file_extension` | `COMBO` | 下拉选项 |
| 必填 | `overwrite` | `BOOLEAN` | 布尔值 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `text` | `STRING` | 文本 |
| 输出 2 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-207"></a>

### Show Spent Time (🚫Deprecated)

工作流标识 `easy showSpentTime`　·　菜单 `EasyUse/🚫 Deprecated`

![Show Spent Time (🚫Deprecated) · 接线图](art/node-207.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |

可作为工作流执行终点。

<a name="node-208"></a>

### ShowAnythingLazy (🚫Deprecated)

工作流标识 `easy showAnythingLazy`　·　菜单 `EasyUse/🚫 Deprecated`

![ShowAnythingLazy (🚫Deprecated) · 接线图](art/node-208.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `anything` | `*` | 通配类型 |
| 输出 1 | `output` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-209"></a>

### StableDiffusion3API (🚫Deprecated)

工作流标识 `easy stableDiffusion3API`　·　菜单 `EasyUse/🚫 Deprecated`

![StableDiffusion3API (🚫Deprecated) · 接线图](art/node-209.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `STRING` | 文本 |
| 必填 | `negative` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `optional_image` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-210"></a>

### Load Images For Loop

工作流标识 `easy loadImagesForLoop`　·　菜单 `image`

![Load Images For Loop · 接线图](art/node-210.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory` | `STRING` | 文本 |
| 可选 | `start_index` | `INT` | 整数 |
| 可选 | `limit` | `INT` | -1 ～ 10000 |
| 可选 | `initial_value1` | `*` | 通配类型 |
| 可选 | `initial_value2` | `*` | 通配类型 |
| 输出 1 | `flow` | `FLOW_CONTROL` | — |
| 输出 2 | `index` | `INT` | 整数 |
| 输出 3 | `image` | `IMAGE` | 图像批次 |
| 输出 4 | `mask` | `MASK` | 遮罩 |
| 输出 5 | `name` | `STRING` | 文本 |
| 输出 6 | `value1` | `*` | 通配类型 |
| 输出 7 | `value2` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)
