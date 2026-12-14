# ComfyUI-Easy-Use · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `easy hiresFix`　·　菜单 `EasyUse/Fix`

```mermaid
flowchart LR
    N["HiresFix"]
    A["model_name · COMBO<br/>rescale_after_model · COMBO<br/>rescale_method · COMBO<br/>rescale · COMBO<br/>另有 8 项"] -->|必填| N
    B["pipe · PIPE_LINE<br/>image · IMAGE<br/>vae · VAE"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE<br/>image · IMAGE<br/>latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `rescale_after_model` | `COMBO` | 下拉选项 |
| 必填 | `rescale_method` | `COMBO` | 下拉选项 |
| 必填 | `rescale` | `COMBO` | 下拉选项 |
| 必填 | `percent` | `INT` | 0 ～ 1000 |
| 必填 | `width` | `INT` | 64 ～ 16384 |
| 必填 | `height` | `INT` | 64 ～ 16384 |
| 必填 | `longer_side` | `INT` | 64 ～ 16384 |
| 必填 | `crop` | `COMBO` | 下拉选项 |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `pipe` | `PIPE_LINE` | — |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |
| 输出 2 | `image` | `IMAGE` | 图像批次 |
| 输出 3 | `latent` | `LATENT` | 潜空间样本 |

可作为工作流执行终点。

<a name="node-22"></a>

### PreDetailerFix

工作流标识 `easy preDetailerFix`　·　菜单 `EasyUse/Fix`

```mermaid
flowchart LR
    N["PreDetailerFix"]
    A["pipe · PIPE_LINE<br/>guide_size · FLOAT<br/>guide_size_for · BOOLEAN<br/>max_size · FLOAT<br/>另有 12 项"] -->|必填| N
    B["bbox_segm_pipe · PIPE_LINE<br/>sam_pipe · PIPE_LINE<br/>optional_image · IMAGE"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `guide_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `guide_size_for` | `BOOLEAN` | 布尔值 |
| 必填 | `max_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `feather` | `INT` | 0 ～ 100 |
| 必填 | `noise_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `force_inpaint` | `BOOLEAN` | 布尔值 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `cycle` | `INT` | 1 ～ 10 |
| 可选 | `bbox_segm_pipe` | `PIPE_LINE` | — |
| 可选 | `sam_pipe` | `PIPE_LINE` | — |
| 可选 | `optional_image` | `IMAGE` | 图像批次 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-23"></a>

### preMaskDetailerFix

工作流标识 `easy preMaskDetailerFix`　·　菜单 `EasyUse/Fix`

```mermaid
flowchart LR
    N["preMaskDetailerFix"]
    A["pipe · PIPE_LINE<br/>mask · MASK<br/>guide_size · FLOAT<br/>guide_size_for · BOOLEAN<br/>另有 14 项"] -->|必填| N
    B["optional_image · IMAGE<br/>inpaint_model · BOOLEAN<br/>noise_mask_feather · INT"] -->|可选| N
    N -->|输出| Z["pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pipe` | `PIPE_LINE` | — |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `guide_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `guide_size_for` | `BOOLEAN` | 布尔值 |
| 必填 | `max_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `mask_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `feather` | `INT` | 0 ～ 100 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 10 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `refiner_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `batch_size` | `INT` | 1 ～ 100 |
| 必填 | `cycle` | `INT` | 1 ～ 10 |
| 可选 | `optional_image` | `IMAGE` | 图像批次 |
| 可选 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 输出 1 | `pipe` | `PIPE_LINE` | — |

<a name="node-24"></a>

### SAMLoader (Pipe)

工作流标识 `easy samLoaderPipe`　·　菜单 `EasyUse/Fix`

```mermaid
flowchart LR
    N["SAMLoader (Pipe)"]
    A["model_name · COMBO<br/>device_mode · COMBO<br/>sam_detection_hint · COMBO<br/>sam_dilation · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["sam_pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `device_mode` | `COMBO` | 下拉选项 |
| 必填 | `sam_detection_hint` | `COMBO` | 下拉选项 |
| 必填 | `sam_dilation` | `INT` | -512 ～ 512 |
| 必填 | `sam_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sam_bbox_expansion` | `INT` | 0 ～ 1000 |
| 必填 | `sam_mask_hint_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sam_mask_hint_use_negative` | `COMBO` | 下拉选项 |
| 输出 1 | `sam_pipe` | `PIPE_LINE` | — |

<a name="node-25"></a>

### UltralyticsDetector (Pipe)

工作流标识 `easy ultralyticsDetectorPipe`　·　菜单 `EasyUse/Fix`

```mermaid
flowchart LR
    N["UltralyticsDetector (Pipe)"]
    A["model_name · COMBO<br/>bbox_threshold · FLOAT<br/>bbox_dilation · INT<br/>bbox_crop_factor · FLOAT"] -->|必填| N
    N -->|输出| Z["bbox_segm_pipe · PIPE_LINE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `bbox_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_dilation` | `INT` | -512 ～ 512 |
| 必填 | `bbox_crop_factor` | `FLOAT` | 1.0 ～ 10 |
| 输出 1 | `bbox_segm_pipe` | `PIPE_LINE` | — |

<a name="node-26"></a>

### Image Batch To Image List

工作流标识 `easy imageBatchToImageList`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Image Batch To Image List"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-27"></a>

### Image Chooser

工作流标识 `easy imageChooser`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Image Chooser"]
    A["mode · COMBO<br/>preview_rescale · FLOAT"] -->|必填| N
    B["images · IMAGE"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | `Always Pause` / `Keep Last Selection` |
| 必填 | `preview_rescale` | `FLOAT` | 0.05 ～ 1.0 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-28"></a>

### Image Color Match

工作流标识 `easy imageColorMatch`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Image Color Match"]
    A["image_ref · IMAGE<br/>image_target · IMAGE<br/>method · COMBO<br/>image_output · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_ref` | `IMAGE` | 图像批次 |
| 必填 | `image_target` | `IMAGE` | 图像批次 |
| 必填 | `method` | `COMBO` | `wavelet` / `adain` / `mkl` / `hm` / `reinhard` / `mvgd` / `hm-mvgd-hm` / `hm-mkl-hm` |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-29"></a>

### Image Detail Transfer

工作流标识 `easy imageDetailTransfer`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Image Detail Transfer"]
    A["target · IMAGE<br/>source · IMAGE<br/>mode · COMBO<br/>blur_sigma · FLOAT<br/>另有 3 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `target` | `IMAGE` | 图像批次 |
| 必填 | `source` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `blur_sigma` | `FLOAT` | 0.1 ～ 100.0 |
| 必填 | `blend_factor` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `image_output` | `COMBO` | 下拉选项 |
| 必填 | `save_prefix` | `STRING` | 文本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-30"></a>

### Image List To Image Batch

工作流标识 `easy imageListToImageBatch`　·　菜单 `EasyUse/Image`

```mermaid
flowchart LR
    N["Image List To Image Batch"]
    A["images · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
