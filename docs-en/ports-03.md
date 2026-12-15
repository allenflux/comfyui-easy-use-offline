# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [HiresFix](#node-21) | `easy hiresFix` | 12 / 3 | `PIPE_LINE` · `IMAGE` · `LATENT` |
| [PreDetailerFix](#node-22) | `easy preDetailerFix` | 16 / 3 | `PIPE_LINE` |
| [preMaskDetailerFix](#node-23) | `easy preMaskDetailerFix` | 18 / 3 | `PIPE_LINE` |
| [SAMLoader (Pipe)](#node-24) | `easy samLoaderPipe` | 8 / 0 | `PIPE_LINE` |
| [UltralyticsDetector (Pipe)](#node-25) | `easy ultralyticsDetectorPipe` | 4 / 0 | `PIPE_LINE` |
| [Image Batch To Image List](#node-26) | `easy imageBatchToImageList` | 1 / 0 | `IMAGE` |
| [Image Chooser](#node-27) | `easy imageChooser` | 2 / 1 | `IMAGE` |
| [Image Color Match](#node-28) | `easy imageColorMatch` | 5 / 0 | `IMAGE` |
| [Image Detail Transfer](#node-29) | `easy imageDetailTransfer` | 7 / 1 | `IMAGE` |
| [Image List To Image Batch](#node-30) | `easy imageListToImageBatch` | 1 / 0 | `IMAGE` |

<a name="node-21"></a>

### HiresFix

Workflow ID `easy hiresFix` · Menu `EasyUse/Fix`

![HiresFix · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `rescale_after_model` | `COMBO` | Dropdown |
| Required | `rescale_method` | `COMBO` | Dropdown |
| Required | `rescale` | `COMBO` | Dropdown |
| Required | `percent` | `INT` | 0 to 1000 |
| Required | `width` | `INT` | 64 to 16384 |
| Required | `height` | `INT` | 64 to 16384 |
| Required | `longer_side` | `INT` | 64 to 16384 |
| Required | `crop` | `COMBO` | Dropdown |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `pipe` | `PIPE_LINE` | — |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `vae` | `VAE` | VAE |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `image` | `IMAGE` | Image batch |
| Output 3 | `latent` | `LATENT` | Latent samples |

This node can serve as a workflow output.

<a name="node-22"></a>

### PreDetailerFix

Workflow ID `easy preDetailerFix` · Menu `EasyUse/Fix`

![PreDetailerFix · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `guide_size` | `FLOAT` | 64 to 16384 |
| Required | `guide_size_for` | `BOOLEAN` | Boolean |
| Required | `max_size` | `FLOAT` | 64 to 16384 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `feather` | `INT` | 0 to 100 |
| Required | `noise_mask` | `BOOLEAN` | Boolean |
| Required | `force_inpaint` | `BOOLEAN` | Boolean |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `wildcard` | `STRING` | Text |
| Required | `cycle` | `INT` | 1 to 10 |
| Optional | `bbox_segm_pipe` | `PIPE_LINE` | — |
| Optional | `sam_pipe` | `PIPE_LINE` | — |
| Optional | `optional_image` | `IMAGE` | Image batch |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-23"></a>

### preMaskDetailerFix

Workflow ID `easy preMaskDetailerFix` · Menu `EasyUse/Fix`

![preMaskDetailerFix · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `mask` | `MASK` | Mask |
| Required | `guide_size` | `FLOAT` | 64 to 16384 |
| Required | `guide_size_for` | `BOOLEAN` | Boolean |
| Required | `max_size` | `FLOAT` | 64 to 16384 |
| Required | `mask_mode` | `BOOLEAN` | Boolean |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `feather` | `INT` | 0 to 100 |
| Required | `crop_factor` | `FLOAT` | 1.0 to 10 |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `refiner_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `batch_size` | `INT` | 1 to 100 |
| Required | `cycle` | `INT` | 1 to 10 |
| Optional | `optional_image` | `IMAGE` | Image batch |
| Optional | `inpaint_model` | `BOOLEAN` | Boolean |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-24"></a>

### SAMLoader (Pipe)

Workflow ID `easy samLoaderPipe` · Menu `EasyUse/Fix`

![SAMLoader (Pipe) · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `device_mode` | `COMBO` | Dropdown |
| Required | `sam_detection_hint` | `COMBO` | Dropdown |
| Required | `sam_dilation` | `INT` | -512 to 512 |
| Required | `sam_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `sam_bbox_expansion` | `INT` | 0 to 1000 |
| Required | `sam_mask_hint_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `sam_mask_hint_use_negative` | `COMBO` | Dropdown |
| Output 1 | `sam_pipe` | `PIPE_LINE` | — |

<a name="node-25"></a>

### UltralyticsDetector (Pipe)

Workflow ID `easy ultralyticsDetectorPipe` · Menu `EasyUse/Fix`

![UltralyticsDetector (Pipe) · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `bbox_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `bbox_dilation` | `INT` | -512 to 512 |
| Required | `bbox_crop_factor` | `FLOAT` | 1.0 to 10 |
| Output 1 | `bbox_segm_pipe` | `PIPE_LINE` | — |

<a name="node-26"></a>

### Image Batch To Image List

Workflow ID `easy imageBatchToImageList` · Menu `EasyUse/Image`

![Image Batch To Image List · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | List |

<a name="node-27"></a>

### Image Chooser

Workflow ID `easy imageChooser` · Menu `EasyUse/Image`

![Image Chooser · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | `Always Pause` / `Keep Last Selection` |
| Required | `preview_rescale` | `FLOAT` | 0.05 to 1.0 |
| Optional | `images` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-28"></a>

### Image Color Match

Workflow ID `easy imageColorMatch` · Menu `EasyUse/Image`

![Image Color Match · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_ref` | `IMAGE` | Image batch |
| Required | `image_target` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | `wavelet` / `adain` / `mkl` / `hm` / `reinhard` / `mvgd` / `hm-mvgd-hm` / `hm-mkl-hm` |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `save_prefix` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-29"></a>

### Image Detail Transfer

Workflow ID `easy imageDetailTransfer` · Menu `EasyUse/Image`

![Image Detail Transfer · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `target` | `IMAGE` | Image batch |
| Required | `source` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `blur_sigma` | `FLOAT` | 0.1 to 100.0 |
| Required | `blend_factor` | `FLOAT` | -10.0 to 10.0 |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-30"></a>

### Image List To Image Batch

Workflow ID `easy imageListToImageBatch` · Menu `EasyUse/Image`

![Image List To Image Batch · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
