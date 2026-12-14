# Easy Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ImagePixelPerfect](#node-41) | `easy imagePixelPerfect` | 2 / 0 | `INT` |
| [ImageRatio](#node-42) | `easy imageRatio` | 1 / 0 | `INT` · `FLOAT` |
| [ImageScaleToNormPixels](#node-43) | `easy imageScaleToNormPixels` | 3 / 0 | `IMAGE` |
| [imagesCountInDirectory](#node-44) | `easy imagesCountInDirectory` | 3 / 0 | `INT` |
| [ImageSize](#node-45) | `easy imageSize` | 1 / 0 | `INT` |
| [ImageSize (LongerSide)](#node-46) | `easy imageSizeByLongerSide` | 1 / 0 | `INT` |
| [ImageSize (Side)](#node-47) | `easy imageSizeBySide` | 2 / 0 | `INT` |
| [imageSplitGrid](#node-48) | `easy imageSplitGrid` | 3 / 0 | `IMAGE` |
| [imageSplitList](#node-49) | `easy imageSplitList` | 1 / 0 | `IMAGE` |
| [imageSplitTiles](#node-50) | `easy imageSplitTiles` | 5 / 1 | `IMAGE` · `MASK` · `OVERLAP` … |

<a name="node-41"></a>

### ImagePixelPerfect

工作流标识 `easy imagePixelPerfect`　·　菜单 `EasyUse/Image`

![ImagePixelPerfect · 接线图](art/node-041.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `resize_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `resolution` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-42"></a>

### ImageRatio

工作流标识 `easy imageRatio`　·　菜单 `EasyUse/Image`

![ImageRatio · 接线图](art/node-042.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `width_ratio_int` | `INT` | 整数 |
| 输出 2 | `height_ratio_int` | `INT` | 整数 |
| 输出 3 | `width_ratio_float` | `FLOAT` | 浮点数 |
| 输出 4 | `height_ratio_float` | `FLOAT` | 浮点数 |

可作为工作流执行终点。

<a name="node-43"></a>

### ImageScaleToNormPixels

工作流标识 `easy imageScaleToNormPixels`　·　菜单 `EasyUse/Image`

![ImageScaleToNormPixels · 接线图](art/node-043.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| 必填 | `scale_by` | `FLOAT` | 0.01 ～ 8.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-44"></a>

### imagesCountInDirectory

工作流标识 `easy imagesCountInDirectory`　·　菜单 `EasyUse/Image`

![imagesCountInDirectory · 接线图](art/node-044.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory` | `STRING` | 文本 |
| 必填 | `start_index` | `INT` | 整数 |
| 必填 | `limit` | `INT` | -1 ～ 10000 |
| 输出 1 | `count` | `INT` | 整数 |

<a name="node-45"></a>

### ImageSize

工作流标识 `easy imageSize`　·　菜单 `EasyUse/Image`

![ImageSize · 接线图](art/node-045.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `width_int` | `INT` | 整数 |
| 输出 2 | `height_int` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-46"></a>

### ImageSize (LongerSide)

工作流标识 `easy imageSizeByLongerSide`　·　菜单 `EasyUse/Image`

![ImageSize (LongerSide) · 接线图](art/node-046.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `resolution` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-47"></a>

### ImageSize (Side)

工作流标识 `easy imageSizeBySide`　·　菜单 `EasyUse/Image`

![ImageSize (Side) · 接线图](art/node-047.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `side` | `COMBO` | 下拉选项 |
| 输出 1 | `resolution` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-48"></a>

### imageSplitGrid

工作流标识 `easy imageSplitGrid`　·　菜单 `EasyUse/Image`

![imageSplitGrid · 接线图](art/node-048.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `row` | `INT` | 1 ～ 10 |
| 必填 | `column` | `INT` | 1 ～ 10 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-49"></a>

### imageSplitList

工作流标识 `easy imageSplitList`　·　菜单 `EasyUse/Image`

![imageSplitList · 接线图](art/node-049.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `images` | `IMAGE` | 图像批次 |
| 输出 3 | `images` | `IMAGE` | 图像批次 |

<a name="node-50"></a>

### imageSplitTiles

工作流标识 `easy imageSplitTiles`　·　菜单 `EasyUse/Image`

![imageSplitTiles · 接线图](art/node-050.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `overlap_ratio` | `FLOAT` | 0 ～ 0.5 |
| 必填 | `overlap_offset` | `INT` | -8192 ～ 8192 |
| 必填 | `tiles_rows` | `INT` | 1 ～ 50 |
| 必填 | `tiles_cols` | `INT` | 1 ～ 50 |
| 可选 | `norm` | `BOOLEAN` | 布尔值 |
| 输出 1 | `tiles` | `IMAGE` | 图像批次 |
| 输出 2 | `masks` | `MASK` | 遮罩 |
| 输出 3 | `overlap` | `OVERLAP` | — |
| 输出 4 | `total` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
