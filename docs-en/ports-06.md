# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [imagesSplitImage](#node-51) | `easy imagesSplitImage` | 1 / 0 | `IMAGE` |
| [imageTilesFromBatch](#node-52) | `easy imageTilesFromBatch` | 4 / 0 | `IMAGE` · `MASK` · `INT` |
| [imageUncropFromBBOX](#node-53) | `easy imageUncropFromBBOX` | 5 / 1 | `IMAGE` |
| [JoinImageBatch](#node-54) | `easy joinImageBatch` | 2 / 0 | `IMAGE` |
| [Make Image For ICLora](#node-55) | `easy makeImageForICLora` | 4 / 3 | `IMAGE` · `MASK` · `INT` |
| [Remove Local Image](#node-56) | `easy removeLocalImage` | 2 / 0 | Output node |
| [Save Image (Simple)](#node-57) | `easy imageSave` | 3 / 0 | Output node |
| [Load Image (Base64)](#node-58) | `easy loadImageBase64` | 3 / 0 | `IMAGE` · `MASK` |
| [Easy Apply BrushNet](#node-59) | `easy applyBrushNet` | 8 / 0 | `PIPE_LINE` |
| [Easy Apply Fooocus Inpaint](#node-60) | `easy applyFooocusInpaint` | 4 / 0 | `MODEL` |

<a name="node-51"></a>

### imagesSplitImage

Workflow ID `easy imagesSplitImage` · Menu `EasyUse/Image`

![imagesSplitImage · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `image1` | `IMAGE` | Image batch |
| Output 2 | `image2` | `IMAGE` | Image batch |
| Output 3 | `image3` | `IMAGE` | Image batch |
| Output 4 | `image4` | `IMAGE` | Image batch |
| Output 5 | `image5` | `IMAGE` | Image batch |

<a name="node-52"></a>

### imageTilesFromBatch

Workflow ID `easy imageTilesFromBatch` · Menu `EasyUse/Image`

![imageTilesFromBatch · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tiles` | `IMAGE` | Image batch |
| Required | `masks` | `MASK` | Mask |
| Required | `overlap` | `OVERLAP` | — |
| Required | `index` | `INT` | 0 to 10000 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `x` | `INT` | Integer |
| Output 4 | `y` | `INT` | Integer |

<a name="node-53"></a>

### imageUncropFromBBOX

Workflow ID `easy imageUncropFromBBOX` · Menu `EasyUse/Image`

![imageUncropFromBBOX · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_image` | `IMAGE` | Image batch |
| Required | `crop_image` | `IMAGE` | Image batch |
| Required | `bbox` | `BBOX` | — |
| Required | `border_blending` | `FLOAT` | 0.0 to 1.0 |
| Required | `use_square_mask` | `BOOLEAN` | Boolean |
| Optional | `optional_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-54"></a>

### JoinImageBatch

Workflow ID `easy joinImageBatch` · Menu `EasyUse/Image`

![JoinImageBatch · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `horizontal` / `vertical` |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-55"></a>

### Make Image For ICLora

Workflow ID `easy makeImageForICLora` · Menu `EasyUse/Image`

![Make Image For ICLora · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_1` | `IMAGE` | Image batch |
| Required | `direction` | `COMBO` | `top-bottom` / `left-right` |
| Required | `pixels` | `INT` | 0 to 16384 |
| Required | `method` | `COMBO` | `uniform height` / `uniform width` / `auto` |
| Optional | `image_2` | `IMAGE` | Image batch |
| Optional | `mask_1` | `MASK` | Mask |
| Optional | `mask_2` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `context_mask` | `MASK` | Mask |
| Output 4 | `width` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |
| Output 6 | `x` | `INT` | Integer |
| Output 7 | `y` | `INT` | Integer |

<a name="node-56"></a>

### Remove Local Image

Workflow ID `easy removeLocalImage` · Menu `EasyUse/Image`

![Remove Local Image · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any` | `*` | Wildcard |
| Required | `file_name` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-57"></a>

### Save Image (Simple)

Workflow ID `easy imageSave` · Menu `EasyUse/Image`

![Save Image (Simple) · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `only_preview` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-58"></a>

### Load Image (Base64)

Workflow ID `easy loadImageBase64` · Menu `EasyUse/Image/LoadImage`

![Load Image (Base64) · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base64_data` | `STRING` | Text |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `save_prefix` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

This node can serve as a workflow output.

<a name="node-59"></a>

### Easy Apply BrushNet

Workflow ID `easy applyBrushNet` · Menu `EasyUse/Inpaint`

![Easy Apply BrushNet · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `brushnet` | `COMBO` | Dropdown |
| Required | `dtype` | `COMBO` | `float16` / `bfloat16` / `float32` / `float64` |
| Required | `scale` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_at` | `INT` | 0 to 10000 |
| Required | `end_at` | `INT` | 0 to 10000 |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-60"></a>

### Easy Apply Fooocus Inpaint

Workflow ID `easy applyFooocusInpaint` · Menu `EasyUse/Inpaint`

![Easy Apply Fooocus Inpaint · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `head` | `COMBO` | Dropdown |
| Required | `patch` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
