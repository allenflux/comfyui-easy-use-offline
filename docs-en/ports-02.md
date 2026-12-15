# Easy Use · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Easy Apply IPAdapter (FaceID Kolors)](#node-11) | `easy ipadapterApplyFaceIDKolors` | 17 / 4 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (From Params)](#node-12) | `easy ipadapterApplyFromParams` | 6 / 2 | `MODEL` · `IPADAPTER` |
| [Easy Apply IPAdapter (Regional)](#node-13) | `easy ipadapterApplyRegional` | 9 / 2 | `PIPE_LINE` · `IPADAPTER_PARAMS` · `CONDITIONING` |
| [Easy Apply IPAdapter (StyleComposition)](#node-14) | `easy ipadapterStyleComposition` | 11 / 5 | `MODEL` · `IPADAPTER` |
| [Easy Apply LoraPrompt](#node-15) | `easy loraPromptApply` | 3 / 1 | `MODEL` · `CLIP` · `STRING` |
| [Easy Apply LoraStack](#node-16) | `easy loraStackApply` | 2 / 1 | `MODEL` · `CLIP` |
| [Easy Apply PuLID](#node-17) | `easy pulIDApply` | 8 / 1 | `MODEL` |
| [Easy Apply PuLID (Advanced)](#node-18) | `easy pulIDApplyADV` | 10 / 1 | `MODEL` |
| [Easy Apply StyleAlign](#node-19) | `easy styleAlignedBatchAlign` | 4 / 0 | `MODEL` |
| [DetailerFix](#node-20) | `easy detailerFix` | 4 / 1 | `PIPE_LINE` · `IMAGE` |

<a name="node-11"></a>

### Easy Apply IPAdapter (FaceID Kolors)

Workflow ID `easy ipadapterApplyFaceIDKolors` · Menu `EasyUse/Adapter`

![Easy Apply IPAdapter (FaceID Kolors) · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `image` | `IMAGE` | Image batch |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `lora_strength` | `FLOAT` | 0 to 1 |
| Required | `provider` | `COMBO` | Dropdown |
| Required | `weight` | `FLOAT` | -1 to 3 |
| Required | `weight_faceidv2` | `FLOAT` | -1 to 5.0 |
| Required | `weight_kolors` | `FLOAT` | -1 to 5.0 |
| Required | `weight_type` | `COMBO` | Dropdown |
| Required | `combine_embeds` | `COMBO` | Dropdown |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `embeds_scaling` | `COMBO` | Dropdown |
| Required | `cache_mode` | `COMBO` | Dropdown |
| Required | `use_tiled` | `BOOLEAN` | Boolean |
| Required | `use_batch` | `BOOLEAN` | Boolean |
| Required | `sharpening` | `FLOAT` | 0.0 to 1.0 |
| Optional | `image_negative` | `IMAGE` | Image batch |
| Optional | `attn_mask` | `MASK` | Mask |
| Optional | `clip_vision` | `CLIP_VISION` | — |
| Optional | `optional_ipadapter` | `IPADAPTER` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `images` | `IMAGE` | Image batch |
| Output 3 | `masks` | `MASK` | Mask |
| Output 4 | `ipadapter` | `IPADAPTER` | — |

<a name="node-12"></a>

### Easy Apply IPAdapter (From Params)

Workflow ID `easy ipadapterApplyFromParams` · Menu `EasyUse/Adapter`

![Easy Apply IPAdapter (From Params) · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `ipadapter_params` | `IPADAPTER_PARAMS` | — |
| Required | `combine_embeds` | `COMBO` | Dropdown |
| Required | `embeds_scaling` | `COMBO` | Dropdown |
| Required | `cache_mode` | `COMBO` | Dropdown |
| Optional | `optional_ipadapter` | `IPADAPTER` | — |
| Optional | `image_negative` | `IMAGE` | Image batch |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `ipadapter` | `IPADAPTER` | — |

<a name="node-13"></a>

### Easy Apply IPAdapter (Regional)

Workflow ID `easy ipadapterApplyRegional` · Menu `EasyUse/Adapter`

![Easy Apply IPAdapter (Regional) · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `positive` | `STRING` | Text |
| Required | `negative` | `STRING` | Text |
| Required | `image_weight` | `FLOAT` | -1.0 to 3.0 |
| Required | `prompt_weight` | `FLOAT` | 0.0 to 10.0 |
| Required | `weight_type` | `COMBO` | Dropdown |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Optional | `mask` | `MASK` | Mask |
| Optional | `optional_ipadapter_params` | `IPADAPTER_PARAMS` | — |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `ipadapter_params` | `IPADAPTER_PARAMS` | — |
| Output 3 | `positive` | `CONDITIONING` | Conditioning |
| Output 4 | `negative` | `CONDITIONING` | Conditioning |

<a name="node-14"></a>

### Easy Apply IPAdapter (StyleComposition)

Workflow ID `easy ipadapterStyleComposition` · Menu `EasyUse/Adapter`

![Easy Apply IPAdapter (StyleComposition) · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `image_style` | `IMAGE` | Image batch |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `weight_style` | `FLOAT` | -1 to 5 |
| Required | `weight_composition` | `FLOAT` | -1 to 5 |
| Required | `expand_style` | `BOOLEAN` | Boolean |
| Required | `combine_embeds` | `COMBO` | Dropdown |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `embeds_scaling` | `COMBO` | Dropdown |
| Required | `cache_mode` | `COMBO` | Dropdown |
| Optional | `image_composition` | `IMAGE` | Image batch |
| Optional | `image_negative` | `IMAGE` | Image batch |
| Optional | `attn_mask` | `MASK` | Mask |
| Optional | `clip_vision` | `CLIP_VISION` | — |
| Optional | `optional_ipadapter` | `IPADAPTER` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `ipadapter` | `IPADAPTER` | — |

<a name="node-15"></a>

### Easy Apply LoraPrompt

Workflow ID `easy loraPromptApply` · Menu `EasyUse/Adapter`

![Easy Apply LoraPrompt · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `positive` | `STRING` | Connected input |
| Optional | `negative` | `STRING` | Connected input |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `positive` | `STRING` | Text |
| Output 4 | `negative` | `STRING` | Text |

<a name="node-16"></a>

### Easy Apply LoraStack

Workflow ID `easy loraStackApply` · Menu `EasyUse/Adapter`

![Easy Apply LoraStack · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_stack` | `LORA_STACK` | — |
| Required | `model` | `MODEL` | Diffusion model |
| Optional | `optional_clip` | `CLIP` | Text encoder |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |

<a name="node-17"></a>

### Easy Apply PuLID

Workflow ID `easy pulIDApply` · Menu `EasyUse/Adapter`

![Easy Apply PuLID · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `pulid_file` | `COMBO` | Dropdown |
| Required | `insightface` | `COMBO` | Dropdown |
| Required | `image` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | `fidelity` / `style` / `neutral` |
| Required | `weight` | `FLOAT` | -1.0 to 5.0 |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Optional | `attn_mask` | `MASK` | Mask |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-18"></a>

### Easy Apply PuLID (Advanced)

Workflow ID `easy pulIDApplyADV` · Menu `EasyUse/Adapter`

![Easy Apply PuLID (Advanced) · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `pulid_file` | `COMBO` | Dropdown |
| Required | `insightface` | `COMBO` | Dropdown |
| Required | `image` | `IMAGE` | Image batch |
| Required | `weight` | `FLOAT` | -1.0 to 5.0 |
| Required | `projection` | `COMBO` | Dropdown |
| Required | `fidelity` | `INT` | 0 to 32 |
| Required | `noise` | `FLOAT` | -1.0 to 1.0 |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Optional | `attn_mask` | `MASK` | Mask |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-19"></a>

### Easy Apply StyleAlign

Workflow ID `easy styleAlignedBatchAlign` · Menu `EasyUse/Adapter`

![Easy Apply StyleAlign · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `share_norm` | `COMBO` | Dropdown |
| Required | `share_attn` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0 to 1.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-20"></a>

### DetailerFix

Workflow ID `easy detailerFix` · Menu `EasyUse/Fix`

![DetailerFix · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image_output` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_prefix` | `STRING` | Text |
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `image` | `IMAGE` | Image batch |
| Output 3 | `cropped_refined` | `IMAGE` | List |
| Output 4 | `cropped_enhanced_alpha` | `IMAGE` | List |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
