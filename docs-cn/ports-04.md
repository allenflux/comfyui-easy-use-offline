# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `easy imageRemBg`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Image Remove Bg"]
    A["images · IMAGE<br/>rem_mode · COMBO<br/>image_output · COMBO<br/>save_prefix · STRING"] -->|必填| N
    B["torchscript_jit · BOOLEAN<br/>add_background · COMBO<br/>refine_foreground · BOOLEAN"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `rem_mode` | `COMBO` | 下拉选项 |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `torchscript_jit` | `BOOLEAN` | 布尔值 |
| 可选 | `add_background` | `COMBO` | 下拉选项 |
| 可选 | `refine_foreground` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

可作为工作流执行终点。

<a name="node-32"></a>

### Image Scale Down

工作流标识 `easy imageScaleDown`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Image Scale Down"]
    A["images · IMAGE<br/>width · INT<br/>height · INT<br/>crop · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `width` | `INT` | 1 ～ 16384 |
| 必填 | `height` | `INT` | 1 ～ 16384 |
| 必填 | `crop` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-33"></a>

### Image Scale Down By

工作流标识 `easy imageScaleDownBy`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Image Scale Down By"]
    A["images · IMAGE<br/>scale_by · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `scale_by` | `FLOAT` | 0.01 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-34"></a>

### Image Scale Down To Size

工作流标识 `easy imageScaleDownToSize`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Image Scale Down To Size"]
    A["images · IMAGE<br/>size · INT<br/>mode · BOOLEAN"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `size` | `INT` | 1 ～ 16384 |
| 必填 | `mode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-35"></a>

### Image To Base64

工作流标识 `easy imageToBase64`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Image To Base64"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-36"></a>

### Image To Prompt

工作流标识 `easy imageInterrogator`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Image To Prompt"]
    A["image · IMAGE<br/>mode · COMBO<br/>use_lowvram · BOOLEAN"] -->|必填| N
    N -->|输出| Z["prompt · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `fast` / `classic` / `best` / `negative` |
| 必填 | `use_lowvram` | `BOOLEAN` | 布尔值 |
| 输出 1 | `prompt` | `STRING` | 列表 |

<a name="node-37"></a>

### imageConcat

工作流标识 `easy imageConcat`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["imageConcat"]
    A["image1 · IMAGE<br/>image2 · IMAGE<br/>direction · COMBO<br/>match_image_size · BOOLEAN"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image1` | `IMAGE` | 图像批次 |
| 必填 | `image2` | `IMAGE` | 图像批次 |
| 必填 | `direction` | `COMBO` | `right` / `down` / `left` / `up` |
| 必填 | `match_image_size` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-38"></a>

### ImageCount

工作流标识 `easy imageCount`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["ImageCount"]
    A["images · IMAGE"] -->|必填| N
    N -->|输出| Z["count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `count` | `INT` | 整数 |

<a name="node-39"></a>

### imageCropFromMask

工作流标识 `easy imageCropFromMask`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["imageCropFromMask"]
    A["image · IMAGE<br/>mask · MASK<br/>image_crop_multi · FLOAT<br/>mask_crop_multi · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["crop_image · IMAGE<br/>crop_mask · MASK<br/>bbox · BBOX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `image_crop_multi` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_crop_multi` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `bbox_smooth_alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `crop_image` | `IMAGE` | 图像批次 |
| 输出 2 | `crop_mask` | `MASK` | 遮罩 |
| 输出 3 | `bbox` | `BBOX` | — |

<a name="node-40"></a>

### ImageInsetCrop

工作流标识 `easy imageInsetCrop`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["ImageInsetCrop"]
    A["image · IMAGE<br/>measurement · COMBO<br/>left · INT<br/>right · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `measurement` | `COMBO` | 下拉选项 |
| 必填 | `left` | `INT` | 0 ～ 16384 |
| 必填 | `right` | `INT` | 0 ～ 16384 |
| 必填 | `top` | `INT` | 0 ～ 16384 |
| 必填 | `bottom` | `INT` | 0 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
