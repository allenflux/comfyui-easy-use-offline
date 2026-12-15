# Easy Use · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [JoyCaption2 (BizyAIR)](#node-1) | `easy joyCaption2API` | 9 / 1 | `STRING` |
| [JoyCaption3 (BizyAIR)](#node-2) | `easy joyCaption3API` | 9 / 1 | `STRING` |
| [Easy Apply CnetStack](#node-3) | `easy controlnetStackApply` | 2 / 0 | `PIPE_LINE` |
| [Easy Apply ICLight](#node-4) | `easy icLightApply` | 7 / 0 | `MODEL` · `IMAGE` |
| [Easy Apply InstantID](#node-5) | `easy instantIDApply` | 11 / 3 | `PIPE_LINE` · `MODEL` · `CONDITIONING` |
| [Easy Apply InstantID (Advanced)](#node-6) | `easy instantIDApplyADV` | 11 / 5 | `PIPE_LINE` · `MODEL` · `CONDITIONING` |
| [Easy Apply IPAdapter](#node-7) | `easy ipadapterApply` | 11 / 2 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (Advanced)](#node-8) | `easy ipadapterApplyADV` | 16 / 5 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (Embeds)](#node-9) | `easy ipadapterApplyEmbeds` | 9 / 2 | `MODEL` · `IPADAPTER` |
| [Easy Apply IPAdapter (Encoder)](#node-10) | `easy ipadapterApplyEncoder` | 5 / 15 | `MODEL` · `CLIP_VISION` · `IPADAPTER` … |

<a name="node-1"></a>

### JoyCaption2 (BizyAIR)

Workflow ID `easy joyCaption2API` · Menu `EasyUse/API`

![JoyCaption2 (BizyAIR) · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `do_sample` | `COMBO` | Dropdown |
| Required | `temperature` | `FLOAT` | 0.0 to 2.0 |
| Required | `max_tokens` | `INT` | 16 to 512 |
| Required | `caption_type` | `COMBO` | Dropdown |
| Required | `caption_length` | `COMBO` | Dropdown |
| Required | `extra_options` | `STRING` | Text |
| Required | `name_input` | `STRING` | Text |
| Required | `custom_prompt` | `STRING` | Text |
| Optional | `apikey_override` | `STRING` | Connected input |
| Output 1 | `caption` | `STRING` | Text |

<a name="node-2"></a>

### JoyCaption3 (BizyAIR)

Workflow ID `easy joyCaption3API` · Menu `EasyUse/API`

![JoyCaption3 (BizyAIR) · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `do_sample` | `COMBO` | Dropdown |
| Required | `temperature` | `FLOAT` | 0.0 to 2.0 |
| Required | `max_tokens` | `INT` | 16 to 512 |
| Required | `caption_type` | `COMBO` | Dropdown |
| Required | `caption_length` | `COMBO` | Dropdown |
| Required | `extra_options` | `STRING` | Text |
| Required | `name_input` | `STRING` | Text |
| Required | `custom_prompt` | `STRING` | Text |
| Optional | `apikey_override` | `STRING` | Connected input |
| Output 1 | `caption` | `STRING` | Text |

<a name="node-3"></a>

### Easy Apply CnetStack

Workflow ID `easy controlnetStackApply` · Menu `EasyUse/Adapter`

![Easy Apply CnetStack · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `controlnet_stack` | `CONTROL_NET_STACK` | — |
| Required | `pipe` | `PIPE_LINE` | — |
| Output 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-4"></a>

### Easy Apply ICLight

Workflow ID `easy icLightApply` · Menu `EasyUse/Adapter`

![Easy Apply ICLight · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `image` | `IMAGE` | Image batch |
| Required | `vae` | `VAE` | VAE |
| Required | `lighting` | `COMBO` | Dropdown |
| Required | `source` | `COMBO` | Dropdown |
| Required | `remove_bg` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `lighting_image` | `IMAGE` | Image batch |

<a name="node-5"></a>

### Easy Apply InstantID

Workflow ID `easy instantIDApply` · Menu `EasyUse/Adapter`

![Easy Apply InstantID · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `instantid_file` | `COMBO` | Dropdown |
| Required | `insightface` | `COMBO` | Dropdown |
| Required | `control_net_name` | `COMBO` | Dropdown |
| Required | `cn_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `cn_soft_weights` | `FLOAT` | 0.0 to 1.0 |
| Required | `weight` | `FLOAT` | 0.0 to 5.0 |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `noise` | `FLOAT` | 0.0 to 1.0 |
| Optional | `image_kps` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Optional | `control_net` | `CONTROL_NET` | ControlNet |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `positive` | `CONDITIONING` | Conditioning |
| Output 4 | `negative` | `CONDITIONING` | Conditioning |

<a name="node-6"></a>

### Easy Apply InstantID (Advanced)

Workflow ID `easy instantIDApplyADV` · Menu `EasyUse/Adapter`

![Easy Apply InstantID (Advanced) · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pipe` | `PIPE_LINE` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `instantid_file` | `COMBO` | Dropdown |
| Required | `insightface` | `COMBO` | Dropdown |
| Required | `control_net_name` | `COMBO` | Dropdown |
| Required | `cn_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `cn_soft_weights` | `FLOAT` | 0.0 to 1.0 |
| Required | `weight` | `FLOAT` | 0.0 to 5.0 |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `noise` | `FLOAT` | 0.0 to 1.0 |
| Optional | `image_kps` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Optional | `control_net` | `CONTROL_NET` | ControlNet |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `pipe` | `PIPE_LINE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `positive` | `CONDITIONING` | Conditioning |
| Output 4 | `negative` | `CONDITIONING` | Conditioning |

<a name="node-7"></a>

### Easy Apply IPAdapter

Workflow ID `easy ipadapterApply` · Menu `EasyUse/Adapter`

![Easy Apply IPAdapter · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `image` | `IMAGE` | Image batch |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `lora_strength` | `FLOAT` | 0 to 1 |
| Required | `provider` | `COMBO` | Dropdown |
| Required | `weight` | `FLOAT` | -1 to 3 |
| Required | `weight_faceidv2` | `FLOAT` | -1 to 5.0 |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `cache_mode` | `COMBO` | Dropdown |
| Required | `use_tiled` | `BOOLEAN` | Boolean |
| Optional | `attn_mask` | `MASK` | Mask |
| Optional | `optional_ipadapter` | `IPADAPTER` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `images` | `IMAGE` | Image batch |
| Output 3 | `masks` | `MASK` | Mask |
| Output 4 | `ipadapter` | `IPADAPTER` | — |

<a name="node-8"></a>

### Easy Apply IPAdapter (Advanced)

Workflow ID `easy ipadapterApplyADV` · Menu `EasyUse/Adapter`

![Easy Apply IPAdapter (Advanced) · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `image` | `IMAGE` | Image batch |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `lora_strength` | `FLOAT` | 0 to 1 |
| Required | `provider` | `COMBO` | Dropdown |
| Required | `weight` | `FLOAT` | -1 to 3 |
| Required | `weight_faceidv2` | `FLOAT` | -1 to 5.0 |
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
| Optional | `layer_weights` | `STRING` | Text |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `images` | `IMAGE` | Image batch |
| Output 3 | `masks` | `MASK` | Mask |
| Output 4 | `ipadapter` | `IPADAPTER` | — |

<a name="node-9"></a>

### Easy Apply IPAdapter (Embeds)

Workflow ID `easy ipadapterApplyEmbeds` · Menu `EasyUse/Adapter`

![Easy Apply IPAdapter (Embeds) · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip_vision` | `CLIP_VISION` | — |
| Required | `ipadapter` | `IPADAPTER` | — |
| Required | `pos_embed` | `EMBEDS` | — |
| Required | `weight` | `FLOAT` | -1 to 3 |
| Required | `weight_type` | `COMBO` | Dropdown |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `embeds_scaling` | `COMBO` | Dropdown |
| Optional | `neg_embed` | `EMBEDS` | — |
| Optional | `attn_mask` | `MASK` | Mask |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `ipadapter` | `IPADAPTER` | — |

<a name="node-10"></a>

### Easy Apply IPAdapter (Encoder)

Workflow ID `easy ipadapterApplyEncoder` · Menu `EasyUse/Adapter`

![Easy Apply IPAdapter (Encoder) · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip_vision` | `CLIP_VISION` | — |
| Required | `image1` | `IMAGE` | Image batch |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `num_embeds` | `INT` | 1 to 4 |
| Optional | `image2` | `IMAGE` | Image batch |
| Optional | `image3` | `IMAGE` | Image batch |
| Optional | `image4` | `IMAGE` | Image batch |
| Optional | `mask1` | `MASK` | Mask |
| Optional | `weight1` | `FLOAT` | -1 to 3 |
| Optional | `mask2` | `MASK` | Mask |
| Optional | `weight2` | `FLOAT` | -1 to 3 |
| Optional | `mask3` | `MASK` | Mask |
| Optional | `weight3` | `FLOAT` | -1 to 3 |
| Optional | `mask4` | `MASK` | Mask |
| Optional | `weight4` | `FLOAT` | -1 to 3 |
| Optional | `combine_method` | `COMBO` | Dropdown |
| Optional | `optional_ipadapter` | `IPADAPTER` | — |
| Optional | `pos_embeds` | `EMBEDS` | — |
| Optional | `neg_embeds` | `EMBEDS` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip_vision` | `CLIP_VISION` | — |
| Output 3 | `ipadapter` | `IPADAPTER` | — |
| Output 4 | `pos_embed` | `EMBEDS` | — |
| Output 5 | `neg_embed` | `EMBEDS` | — |

[Node index](nodes.md) · [Next](ports-02.md)
