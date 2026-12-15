# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `easy imagePixelPerfect` · Menu `EasyUse/Image`

![ImagePixelPerfect · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `resize_mode` | `COMBO` | Dropdown |
| Output 1 | `resolution` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-42"></a>

### ImageRatio

Workflow ID `easy imageRatio` · Menu `EasyUse/Image`

![ImageRatio · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `width_ratio_int` | `INT` | Integer |
| Output 2 | `height_ratio_int` | `INT` | Integer |
| Output 3 | `width_ratio_float` | `FLOAT` | Float |
| Output 4 | `height_ratio_float` | `FLOAT` | Float |

This node can serve as a workflow output.

<a name="node-43"></a>

### ImageScaleToNormPixels

Workflow ID `easy imageScaleToNormPixels` · Menu `EasyUse/Image`

![ImageScaleToNormPixels · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| Required | `scale_by` | `FLOAT` | 0.01 to 8.0 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-44"></a>

### imagesCountInDirectory

Workflow ID `easy imagesCountInDirectory` · Menu `EasyUse/Image`

![imagesCountInDirectory · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `directory` | `STRING` | Text |
| Required | `start_index` | `INT` | Integer |
| Required | `limit` | `INT` | -1 to 10000 |
| Output 1 | `count` | `INT` | Integer |

<a name="node-45"></a>

### ImageSize

Workflow ID `easy imageSize` · Menu `EasyUse/Image`

![ImageSize · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `width_int` | `INT` | Integer |
| Output 2 | `height_int` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-46"></a>

### ImageSize (LongerSide)

Workflow ID `easy imageSizeByLongerSide` · Menu `EasyUse/Image`

![ImageSize (LongerSide) · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `resolution` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-47"></a>

### ImageSize (Side)

Workflow ID `easy imageSizeBySide` · Menu `EasyUse/Image`

![ImageSize (Side) · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `side` | `COMBO` | Dropdown |
| Output 1 | `resolution` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-48"></a>

### imageSplitGrid

Workflow ID `easy imageSplitGrid` · Menu `EasyUse/Image`

![imageSplitGrid · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `row` | `INT` | 1 to 10 |
| Required | `column` | `INT` | 1 to 10 |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-49"></a>

### imageSplitList

Workflow ID `easy imageSplitList` · Menu `EasyUse/Image`

![imageSplitList · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `images` | `IMAGE` | Image batch |
| Output 3 | `images` | `IMAGE` | Image batch |

<a name="node-50"></a>

### imageSplitTiles

Workflow ID `easy imageSplitTiles` · Menu `EasyUse/Image`

![imageSplitTiles · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `overlap_ratio` | `FLOAT` | 0 to 0.5 |
| Required | `overlap_offset` | `INT` | -8192 to 8192 |
| Required | `tiles_rows` | `INT` | 1 to 50 |
| Required | `tiles_cols` | `INT` | 1 to 50 |
| Optional | `norm` | `BOOLEAN` | Boolean |
| Output 1 | `tiles` | `IMAGE` | Image batch |
| Output 2 | `masks` | `MASK` | Mask |
| Output 3 | `overlap` | `OVERLAP` | — |
| Output 4 | `total` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
