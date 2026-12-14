# Easy Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [imagesSplitImage](#node-51) | `easy imagesSplitImage` | 1 / 0 | `IMAGE` |
| [imageTilesFromBatch](#node-52) | `easy imageTilesFromBatch` | 4 / 0 | `IMAGE` · `MASK` · `INT` |
| [imageUncropFromBBOX](#node-53) | `easy imageUncropFromBBOX` | 5 / 1 | `IMAGE` |
| [JoinImageBatch](#node-54) | `easy joinImageBatch` | 2 / 0 | `IMAGE` |
| [Make Image For ICLora](#node-55) | `easy makeImageForICLora` | 4 / 3 | `IMAGE` · `MASK` · `INT` |
| [Remove Local Image](#node-56) | `easy removeLocalImage` | 2 / 0 | 执行终点 |
| [Save Image (Simple)](#node-57) | `easy imageSave` | 3 / 0 | 执行终点 |
| [Load Image (Base64)](#node-58) | `easy loadImageBase64` | 3 / 0 | `IMAGE` · `MASK` |
| [Easy Apply BrushNet](#node-59) | `easy applyBrushNet` | 8 / 0 | `PIPE_LINE` |
| [Easy Apply Fooocus Inpaint](#node-60) | `easy applyFooocusInpaint` | 4 / 0 | `MODEL` |

<a name="node-51"></a>

### imagesSplitImage

工作流标识 `easy imagesSplitImage`　·　菜单 `EasyUse/Image`

![imagesSplitImage · 接线图](art/node-051.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `image1` | `IMAGE` | 图像批次 |
| 输出 2 | `image2` | `IMAGE` | 图像批次 |
| 输出 3 | `image3` | `IMAGE` | 图像批次 |
| 输出 4 | `image4` | `IMAGE` | 图像批次 |
| 输出 5 | `image5` | `IMAGE` | 图像批次 |

<a name="node-52"></a>

### imageTilesFromBatch

工作流标识 `easy imageTilesFromBatch`　·　菜单 `EasyUse/Image`

![imageTilesFromBatch · 接线图](art/node-052.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tiles` | `IMAGE` | 图像批次 |
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `overlap` | `OVERLAP` | — |
| 必填 | `index` | `INT` | 0 ～ 10000 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `x` | `INT` | 整数 |
| 输出 4 | `y` | `INT` | 整数 |

<a name="node-53"></a>

### imageUncropFromBBOX

工作流标识 `easy imageUncropFromBBOX`　·　菜单 `EasyUse/Image`

![imageUncropFromBBOX · 接线图](art/node-053.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_image` | `IMAGE` | 图像批次 |
| 必填 | `crop_image` | `IMAGE` | 图像批次 |
| 必填 | `bbox` | `BBOX` | — |
| 必填 | `border_blending` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `use_square_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `optional_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-54"></a>

### JoinImageBatch

工作流标识 `easy joinImageBatch`　·　菜单 `EasyUse/Image`

![JoinImageBatch · 接线图](art/node-054.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `horizontal` / `vertical` |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-55"></a>

### Make Image For ICLora

工作流标识 `easy makeImageForICLora`　·　菜单 `EasyUse/Image`

![Make Image For ICLora · 接线图](art/node-055.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_1` | `IMAGE` | 图像批次 |
| 必填 | `direction` | `COMBO` | `top-bottom` / `left-right` |
| 必填 | `pixels` | `INT` | 0 ～ 16384 |
| 必填 | `method` | `COMBO` | `uniform height` / `uniform width` / `auto` |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 可选 | `mask_1` | `MASK` | 遮罩 |
| 可选 | `mask_2` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `context_mask` | `MASK` | 遮罩 |
| 输出 4 | `width` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |
| 输出 6 | `x` | `INT` | 整数 |
| 输出 7 | `y` | `INT` | 整数 |

<a name="node-56"></a>

### Remove Local Image

工作流标识 `easy removeLocalImage`　·　菜单 `EasyUse/Image`

![Remove Local Image · 接线图](art/node-056.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 必填 | `file_name` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-57"></a>

### Save Image (Simple)

工作流标识 `easy imageSave`　·　菜单 `EasyUse/Image`

![Save Image (Simple) · 接线图](art/node-057.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `only_preview` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-58"></a>

### Load Image (Base64)

工作流标识 `easy loadImageBase64`　·　菜单 `EasyUse/Image/LoadImage`

![Load Image (Base64) · 接线图](art/node-058.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base64_data` | `STRING` | 文本 |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

可作为工作流执行终点。

<a name="node-59"></a>

### Easy Apply BrushNet

工作流标识 `easy applyBrushNet`　·　菜单 `EasyUse/Inpaint`

![Easy Apply BrushNet · 接线图](art/node-059.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `brushnet` | `COMBO` | 下拉选项 |
| 必填 | `dtype` | `COMBO` | `float16` / `bfloat16` / `float32` / `float64` |
| 必填 | `scale` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_at` | `INT` | 0 ～ 10000 |
| 必填 | `end_at` | `INT` | 0 ～ 10000 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-60"></a>

### Easy Apply Fooocus Inpaint

工作流标识 `easy applyFooocusInpaint`　·　菜单 `EasyUse/Inpaint`

![Easy Apply Fooocus Inpaint · 接线图](art/node-060.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `head` | `COMBO` | 下拉选项 |
| 必填 | `patch` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
