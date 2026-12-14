# ComfyUI-Easy-Use · 接线图册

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

```mermaid
flowchart LR
    N["imagesSplitImage"]
    A["images · IMAGE"] -->|必填| N
    N -->|输出| Z["image1 · IMAGE<br/>image2 · IMAGE<br/>image3 · IMAGE<br/>image4 · IMAGE<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["imageTilesFromBatch"]
    A["tiles · IMAGE<br/>masks · MASK<br/>overlap · OVERLAP<br/>index · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>x · INT<br/>y · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["imageUncropFromBBOX"]
    A["original_image · IMAGE<br/>crop_image · IMAGE<br/>bbox · BBOX<br/>border_blending · FLOAT<br/>另有 1 项"] -->|必填| N
    B["optional_mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["JoinImageBatch"]
    A["images · IMAGE<br/>mode · COMBO"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `horizontal` / `vertical` |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-55"></a>

### Make Image For ICLora

工作流标识 `easy makeImageForICLora`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Make Image For ICLora"]
    A["image_1 · IMAGE<br/>direction · COMBO<br/>pixels · INT<br/>method · COMBO"] -->|必填| N
    B["image_2 · IMAGE<br/>mask_1 · MASK<br/>mask_2 · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>context_mask · MASK<br/>width · INT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Remove Local Image"]
    A["any · *<br/>file_name · STRING"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 必填 | `file_name` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-57"></a>

### Save Image (Simple)

工作流标识 `easy imageSave`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Save Image (Simple)"]
    A["images · IMAGE<br/>filename_prefix · STRING<br/>only_preview · BOOLEAN"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `only_preview` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-58"></a>

### Load Image (Base64)

工作流标识 `easy loadImageBase64`　·　菜单 `EasyUse/Image/LoadImage`

```mermaid
flowchart LR
    N["Load Image (Base64)"]
    A["base64_data · STRING<br/>image_output · COMBO<br/>save_prefix · STRING"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Easy Apply BrushNet"]
    A["pipe · PIPE_LINE<br/>image · IMAGE<br/>mask · MASK<br/>brushnet · COMBO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Easy Apply Fooocus Inpaint"]
    A["model · MODEL<br/>latent · LATENT<br/>head · COMBO<br/>patch · COMBO"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `head` | `COMBO` | 下拉选项 |
| 必填 | `patch` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
