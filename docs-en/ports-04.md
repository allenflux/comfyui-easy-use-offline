# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Remove Bg](#node-31) | `easy imageRemBg` | 4 / 3 | `IMAGE` · `MASK` |
| [Image Scale Down](#node-32) | `easy imageScaleDown` | 4 / 0 | `IMAGE` |
| [Image Scale Down By](#node-33) | `easy imageScaleDownBy` | 2 / 0 | `IMAGE` |
| [Image Scale Down To Size](#node-34) | `easy imageScaleDownToSize` | 3 / 0 | `IMAGE` |
| [Image To Base64](#node-35) | `easy imageToBase64` | 1 / 0 | `STRING` |
| [Image To Prompt](#node-36) | `easy imageInterrogator` | 3 / 0 | `STRING` |
| [imageConcat](#node-37) | `easy imageConcat` | 4 / 0 | `IMAGE` |
| [ImageCount](#node-38) | `easy imageCount` | 1 / 0 | `INT` |
| [imageCropFromMask](#node-39) | `easy imageCropFromMask` | 5 / 0 | `IMAGE` · `MASK` · `BBOX` |
| [ImageInsetCrop](#node-40) | `easy imageInsetCrop` | 6 / 0 | `IMAGE` |

<a name="node-31"></a>

### Image Remove Bg

Workflow ID `easy imageRemBg` · Menu `EasyUse/Image`

![Image Remove Bg · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `rem_mode` | `COMBO` | Dropdown |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `torchscript_jit` | `BOOLEAN` | Boolean |
| Optional | `add_background` | `COMBO` | Dropdown |
| Optional | `refine_foreground` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

This node can serve as a workflow output.

<a name="node-32"></a>

### Image Scale Down

Workflow ID `easy imageScaleDown` · Menu `EasyUse/Image`

![Image Scale Down · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `width` | `INT` | 1 to 16384 |
| Required | `height` | `INT` | 1 to 16384 |
| Required | `crop` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-33"></a>

### Image Scale Down By

Workflow ID `easy imageScaleDownBy` · Menu `EasyUse/Image`

![Image Scale Down By · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `scale_by` | `FLOAT` | 0.01 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-34"></a>

### Image Scale Down To Size

Workflow ID `easy imageScaleDownToSize` · Menu `EasyUse/Image`

![Image Scale Down To Size · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `size` | `INT` | 1 to 16384 |
| Required | `mode` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-35"></a>

### Image To Base64

Workflow ID `easy imageToBase64` · Menu `EasyUse/Image`

![Image To Base64 · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-36"></a>

### Image To Prompt

Workflow ID `easy imageInterrogator` · Menu `EasyUse/Image`

![Image To Prompt · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `fast` / `classic` / `best` / `negative` |
| Required | `use_lowvram` | `BOOLEAN` | Boolean |
| Output 1 | `prompt` | `STRING` | List |

<a name="node-37"></a>

### imageConcat

Workflow ID `easy imageConcat` · Menu `EasyUse/Image`

![imageConcat · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image1` | `IMAGE` | Image batch |
| Required | `image2` | `IMAGE` | Image batch |
| Required | `direction` | `COMBO` | `right` / `down` / `left` / `up` |
| Required | `match_image_size` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-38"></a>

### ImageCount

Workflow ID `easy imageCount` · Menu `EasyUse/Image`

![ImageCount · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `count` | `INT` | Integer |

<a name="node-39"></a>

### imageCropFromMask

Workflow ID `easy imageCropFromMask` · Menu `EasyUse/Image`

![imageCropFromMask · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `image_crop_multi` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_crop_multi` | `FLOAT` | 0.0 to 10.0 |
| Required | `bbox_smooth_alpha` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `crop_image` | `IMAGE` | Image batch |
| Output 2 | `crop_mask` | `MASK` | Mask |
| Output 3 | `bbox` | `BBOX` | — |

<a name="node-40"></a>

### ImageInsetCrop

Workflow ID `easy imageInsetCrop` · Menu `EasyUse/Image`

![ImageInsetCrop · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `measurement` | `COMBO` | Dropdown |
| Required | `left` | `INT` | 0 to 16384 |
| Required | `right` | `INT` | 0 to 16384 |
| Required | `top` | `INT` | 0 to 16384 |
| Required | `bottom` | `INT` | 0 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
