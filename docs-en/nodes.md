# Easy Use · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [EasyUse/API](#group-1) (2)
- [EasyUse/Adapter](#group-2) (17)
- [EasyUse/Fix](#group-3) (6)
- [EasyUse/Image](#group-4) (32)
- [EasyUse/Image/LoadImage](#group-5) (1)
- [EasyUse/Inpaint](#group-6) (4)
- [EasyUse/Loaders](#group-7) (20)
- [EasyUse/Logic](#group-8) (26)
- [EasyUse/Logic/For Loop](#group-9) (2)
- [EasyUse/Logic/Index Switch](#group-10) (4)
- [EasyUse/Logic/Math](#group-11) (6)
- [EasyUse/Logic/Switch](#group-12) (2)
- [EasyUse/Logic/Type](#group-13) (6)
- [EasyUse/Logic/While Loop](#group-14) (2)
- [EasyUse/Pipe](#group-15) (8)
- [EasyUse/PreSampling](#group-16) (10)
- [EasyUse/Prompt](#group-17) (13)
- [EasyUse/Sampler](#group-18) (11)
- [EasyUse/Seed](#group-19) (3)
- [EasyUse/Segmentation](#group-20) (1)
- [EasyUse/Util](#group-21) (6)
- [EasyUse/XY Inputs](#group-22) (16)
- [EasyUse/🚫 Deprecated](#group-23) (11)
- [image](#group-24) (1)

</details>

<a name="group-1"></a>

### EasyUse/API

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [JoyCaption2 (BizyAIR)](ports-01.md#node-1) | `easy joyCaption2API` | 9 / 1 | `STRING` |
| [JoyCaption3 (BizyAIR)](ports-01.md#node-2) | `easy joyCaption3API` | 9 / 1 | `STRING` |

<a name="group-2"></a>

### EasyUse/Adapter

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Easy Apply CnetStack](ports-01.md#node-3) | `easy controlnetStackApply` | 2 / 0 | `PIPE_LINE` |
| [Easy Apply ICLight](ports-01.md#node-4) | `easy icLightApply` | 7 / 0 | `MODEL` · `IMAGE` |
| [Easy Apply InstantID](ports-01.md#node-5) | `easy instantIDApply` | 11 / 3 | `PIPE_LINE` · `MODEL` · `CONDITIONING` |
| [Easy Apply InstantID (Advanced)](ports-01.md#node-6) | `easy instantIDApplyADV` | 11 / 5 | `PIPE_LINE` · `MODEL` · `CONDITIONING` |
| [Easy Apply IPAdapter](ports-01.md#node-7) | `easy ipadapterApply` | 11 / 2 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (Advanced)](ports-01.md#node-8) | `easy ipadapterApplyADV` | 16 / 5 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (Embeds)](ports-01.md#node-9) | `easy ipadapterApplyEmbeds` | 9 / 2 | `MODEL` · `IPADAPTER` |
| [Easy Apply IPAdapter (Encoder)](ports-01.md#node-10) | `easy ipadapterApplyEncoder` | 5 / 15 | `MODEL` · `CLIP_VISION` · `IPADAPTER` … |
| [Easy Apply IPAdapter (FaceID Kolors)](ports-02.md#node-11) | `easy ipadapterApplyFaceIDKolors` | 17 / 4 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (From Params)](ports-02.md#node-12) | `easy ipadapterApplyFromParams` | 6 / 2 | `MODEL` · `IPADAPTER` |
| [Easy Apply IPAdapter (Regional)](ports-02.md#node-13) | `easy ipadapterApplyRegional` | 9 / 2 | `PIPE_LINE` · `IPADAPTER_PARAMS` · `CONDITIONING` |
| [Easy Apply IPAdapter (StyleComposition)](ports-02.md#node-14) | `easy ipadapterStyleComposition` | 11 / 5 | `MODEL` · `IPADAPTER` |
| [Easy Apply LoraPrompt](ports-02.md#node-15) | `easy loraPromptApply` | 3 / 1 | `MODEL` · `CLIP` · `STRING` |
| [Easy Apply LoraStack](ports-02.md#node-16) | `easy loraStackApply` | 2 / 1 | `MODEL` · `CLIP` |
| [Easy Apply PuLID](ports-02.md#node-17) | `easy pulIDApply` | 8 / 1 | `MODEL` |
| [Easy Apply PuLID (Advanced)](ports-02.md#node-18) | `easy pulIDApplyADV` | 10 / 1 | `MODEL` |
| [Easy Apply StyleAlign](ports-02.md#node-19) | `easy styleAlignedBatchAlign` | 4 / 0 | `MODEL` |

<a name="group-3"></a>

### EasyUse/Fix

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [DetailerFix](ports-02.md#node-20) | `easy detailerFix` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [HiresFix](ports-03.md#node-21) | `easy hiresFix` | 12 / 3 | `PIPE_LINE` · `IMAGE` · `LATENT` |
| [PreDetailerFix](ports-03.md#node-22) | `easy preDetailerFix` | 16 / 3 | `PIPE_LINE` |
| [preMaskDetailerFix](ports-03.md#node-23) | `easy preMaskDetailerFix` | 18 / 3 | `PIPE_LINE` |
| [SAMLoader (Pipe)](ports-03.md#node-24) | `easy samLoaderPipe` | 8 / 0 | `PIPE_LINE` |
| [UltralyticsDetector (Pipe)](ports-03.md#node-25) | `easy ultralyticsDetectorPipe` | 4 / 0 | `PIPE_LINE` |

<a name="group-4"></a>

### EasyUse/Image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Batch To Image List](ports-03.md#node-26) | `easy imageBatchToImageList` | 1 / 0 | `IMAGE` |
| [Image Chooser](ports-03.md#node-27) | `easy imageChooser` | 2 / 1 | `IMAGE` |
| [Image Color Match](ports-03.md#node-28) | `easy imageColorMatch` | 5 / 0 | `IMAGE` |
| [Image Detail Transfer](ports-03.md#node-29) | `easy imageDetailTransfer` | 7 / 1 | `IMAGE` |
| [Image List To Image Batch](ports-03.md#node-30) | `easy imageListToImageBatch` | 1 / 0 | `IMAGE` |
| [Image Remove Bg](ports-04.md#node-31) | `easy imageRemBg` | 4 / 3 | `IMAGE` · `MASK` |
| [Image Scale Down](ports-04.md#node-32) | `easy imageScaleDown` | 4 / 0 | `IMAGE` |
| [Image Scale Down By](ports-04.md#node-33) | `easy imageScaleDownBy` | 2 / 0 | `IMAGE` |
| [Image Scale Down To Size](ports-04.md#node-34) | `easy imageScaleDownToSize` | 3 / 0 | `IMAGE` |
| [Image To Base64](ports-04.md#node-35) | `easy imageToBase64` | 1 / 0 | `STRING` |
| [Image To Prompt](ports-04.md#node-36) | `easy imageInterrogator` | 3 / 0 | `STRING` |
| [imageConcat](ports-04.md#node-37) | `easy imageConcat` | 4 / 0 | `IMAGE` |
| [ImageCount](ports-04.md#node-38) | `easy imageCount` | 1 / 0 | `INT` |
| [imageCropFromMask](ports-04.md#node-39) | `easy imageCropFromMask` | 5 / 0 | `IMAGE` · `MASK` · `BBOX` |
| [ImageInsetCrop](ports-04.md#node-40) | `easy imageInsetCrop` | 6 / 0 | `IMAGE` |
| [ImagePixelPerfect](ports-05.md#node-41) | `easy imagePixelPerfect` | 2 / 0 | `INT` |
| [ImageRatio](ports-05.md#node-42) | `easy imageRatio` | 1 / 0 | `INT` · `FLOAT` |
| [ImageScaleToNormPixels](ports-05.md#node-43) | `easy imageScaleToNormPixels` | 3 / 0 | `IMAGE` |
| [imagesCountInDirectory](ports-05.md#node-44) | `easy imagesCountInDirectory` | 3 / 0 | `INT` |
| [ImageSize](ports-05.md#node-45) | `easy imageSize` | 1 / 0 | `INT` |
| [ImageSize (LongerSide)](ports-05.md#node-46) | `easy imageSizeByLongerSide` | 1 / 0 | `INT` |
| [ImageSize (Side)](ports-05.md#node-47) | `easy imageSizeBySide` | 2 / 0 | `INT` |
| [imageSplitGrid](ports-05.md#node-48) | `easy imageSplitGrid` | 3 / 0 | `IMAGE` |
| [imageSplitList](ports-05.md#node-49) | `easy imageSplitList` | 1 / 0 | `IMAGE` |
| [imageSplitTiles](ports-05.md#node-50) | `easy imageSplitTiles` | 5 / 1 | `IMAGE` · `MASK` · `OVERLAP` … |
| [imagesSplitImage](ports-06.md#node-51) | `easy imagesSplitImage` | 1 / 0 | `IMAGE` |
| [imageTilesFromBatch](ports-06.md#node-52) | `easy imageTilesFromBatch` | 4 / 0 | `IMAGE` · `MASK` · `INT` |
| [imageUncropFromBBOX](ports-06.md#node-53) | `easy imageUncropFromBBOX` | 5 / 1 | `IMAGE` |
| [JoinImageBatch](ports-06.md#node-54) | `easy joinImageBatch` | 2 / 0 | `IMAGE` |
| [Make Image For ICLora](ports-06.md#node-55) | `easy makeImageForICLora` | 4 / 3 | `IMAGE` · `MASK` · `INT` |
| [Remove Local Image](ports-06.md#node-56) | `easy removeLocalImage` | 2 / 0 | Output node |
| [Save Image (Simple)](ports-06.md#node-57) | `easy imageSave` | 3 / 0 | Output node |

<a name="group-5"></a>

### EasyUse/Image/LoadImage

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Load Image (Base64)](ports-06.md#node-58) | `easy loadImageBase64` | 3 / 0 | `IMAGE` · `MASK` |

<a name="group-6"></a>

### EasyUse/Inpaint

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Easy Apply BrushNet](ports-06.md#node-59) | `easy applyBrushNet` | 8 / 0 | `PIPE_LINE` |
| [Easy Apply Fooocus Inpaint](ports-06.md#node-60) | `easy applyFooocusInpaint` | 4 / 0 | `MODEL` |
| [Easy Apply Inpaint](ports-07.md#node-61) | `easy applyInpaint` | 12 / 1 | `PIPE_LINE` |
| [Easy Apply PowerPaint](ports-07.md#node-62) | `easy applyPowerPaint` | 12 / 0 | `PIPE_LINE` |

<a name="group-7"></a>

### EasyUse/Loaders

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [EasyCascadeLoader](ports-07.md#node-63) | `easy cascadeLoader` | 14 / 1 | `PIPE_LINE` · `MODEL` · `LATENT` … |
| [EasyControlnet](ports-07.md#node-64) | `easy controlnetLoader` | 3 / 3 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnet (Advanced)](ports-07.md#node-65) | `easy controlnetLoaderADV` | 3 / 5 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnet++](ports-07.md#node-66) | `easy controlnetLoader++` | 3 / 6 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnetStack](ports-07.md#node-67) | `easy controlnetStack` | 3 / 19 | `CONTROL_NET_STACK` |
| [EasyDiffusionModelLoader](ports-07.md#node-68) | `easy diffusionModelLoader` | 9 / 3 | `PIPE_LINE` · `MODEL` · `VAE` … |
| [EasyLLLite](ports-07.md#node-69) | `easy LLLiteLoader` | 7 / 0 | `MODEL` |
| [EasyLoader (A1111)](ports-07.md#node-70) | `easy a1111Loader` | 12 / 3 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Comfy)](ports-08.md#node-71) | `easy comfyLoader` | 12 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Flux)](ports-08.md#node-72) | `easy fluxLoader` | 10 / 5 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Full)](ports-08.md#node-73) | `easy fullLoader` | 17 / 6 | `PIPE_LINE` · `MODEL` · `VAE` … |
| [EasyLoader (HunyuanDiT)](ports-08.md#node-74) | `easy hunyuanDiTLoader` | 11 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Kolors)](ports-08.md#node-75) | `easy kolorsLoader` | 12 / 4 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Mochi)](ports-08.md#node-76) | `easy mochiLoader` | 9 / 3 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (PixArt)](ports-08.md#node-77) | `easy pixArtLoader` | 17 / 1 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (SV3D)](ports-08.md#node-78) | `easy sv3dLoader` | 8 / 1 | `PIPE_LINE` · `MODEL` · `STRING` |
| [EasyLoader (SVD)](ports-08.md#node-79) | `easy svdLoader` | 11 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Zero123)](ports-08.md#node-80) | `easy zero123Loader` | 8 / 0 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoraStack](ports-09.md#node-81) | `easy loraStack` | 3 / 41 | `LORA_STACK` |
| [EasyLoraSwitcher](ports-09.md#node-82) | `easy loraSwitcher` | 4 / 51 | `LORA_STACK` · `*` |

<a name="group-8"></a>

### EasyUse/Logic

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy ab](ports-09.md#node-83) | `easy ab` | 2 / 0 | `*` |
| [easy anythingInversedSwitch](ports-09.md#node-84) | `easy anythingInversedSwitch` | 2 / 0 | `*` |
| [easy batchAnything](ports-09.md#node-85) | `easy batchAnything` | 2 / 0 | `*` |
| [easy blocker](ports-09.md#node-86) | `easy blocker` | 2 / 0 | `*` |
| [easy cleanGpuUsed](ports-09.md#node-87) | `easy cleanGpuUsed` | 1 / 0 | `*` |
| [easy clearCacheAll](ports-09.md#node-88) | `easy clearCacheAll` | 1 / 0 | `*` |
| [easy clearCacheKey](ports-09.md#node-89) | `easy clearCacheKey` | 2 / 0 | `*` |
| [easy convertAnything](ports-09.md#node-90) | `easy convertAnything` | 2 / 0 | `*` |
| [easy ifElse](ports-10.md#node-91) | `easy ifElse` | 3 / 0 | `*` |
| [easy indexAnything](ports-10.md#node-92) | `easy indexAnything` | 2 / 0 | `*` |
| [easy isFileExist](ports-10.md#node-93) | `easy isFileExist` | 3 / 0 | `BOOLEAN` |
| [easy isMaskEmpty](ports-10.md#node-94) | `easy isMaskEmpty` | 1 / 0 | `BOOLEAN` |
| [easy isNone](ports-10.md#node-95) | `easy isNone` | 1 / 0 | `BOOLEAN` |
| [easy isSDXL](ports-10.md#node-96) | `easy isSDXL` | 0 / 2 | `BOOLEAN` |
| [easy lengthAnything](ports-10.md#node-97) | `easy lengthAnything` | 1 / 0 | `INT` |
| [easy outputToList](ports-10.md#node-98) | `easy outputToList` | 1 / 0 | `*` |
| [easy PassOrNone](ports-10.md#node-99) | `easy PassOrNone` | 0 / 2 | `*` · `BOOLEAN` |
| [easy pixels](ports-10.md#node-100) | `easy pixels` | 5 / 0 | `INT` · `*` |
| [easy saveText](ports-11.md#node-101) | `easy saveText` | 5 / 1 | `STRING` · `IMAGE` |
| [easy showAnything](ports-11.md#node-102) | `easy showAnything` | 0 / 1 | `*` |
| [easy showTensorShape](ports-11.md#node-103) | `easy showTensorShape` | 1 / 0 | Output node |
| [easy sleep](ports-11.md#node-104) | `easy sleep` | 2 / 0 | `*` |
| [easy stringJoinLines](ports-11.md#node-105) | `easy stringJoinLines` | 2 / 0 | `STRING` |
| [easy stringToFloatList](ports-11.md#node-106) | `easy stringToFloatList` | 1 / 0 | `FLOAT` |
| [easy stringToIntList](ports-11.md#node-107) | `easy stringToIntList` | 1 / 0 | `INT` |
| [easy xyAny](ports-11.md#node-108) | `easy xyAny` | 3 / 0 | `*` |

<a name="group-9"></a>

### EasyUse/Logic/For Loop

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [For Loop End](ports-11.md#node-109) | `easy forLoopEnd` | 1 / 19 | `*` |
| [For Loop Start](ports-11.md#node-110) | `easy forLoopStart` | 1 / 19 | `FLOW_CONTROL` · `INT` · `*` |

<a name="group-10"></a>

### EasyUse/Logic/Index Switch

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy anythingIndexSwitch](ports-12.md#node-111) | `easy anythingIndexSwitch` | 1 / 20 | `*` |
| [easy conditioningIndexSwitch](ports-12.md#node-112) | `easy conditioningIndexSwitch` | 1 / 20 | `CONDITIONING` |
| [easy imageIndexSwitch](ports-12.md#node-113) | `easy imageIndexSwitch` | 1 / 20 | `IMAGE` |
| [easy textIndexSwitch](ports-12.md#node-114) | `easy textIndexSwitch` | 1 / 20 | `STRING` |

<a name="group-11"></a>

### EasyUse/Logic/Math

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy compare](ports-12.md#node-115) | `easy compare` | 0 / 3 | `BOOLEAN` |
| [easy mathFloat](ports-12.md#node-116) | `easy mathFloat` | 3 / 0 | `FLOAT` |
| [easy mathInt](ports-12.md#node-117) | `easy mathInt` | 3 / 0 | `INT` |
| [easy mathString](ports-12.md#node-118) | `easy mathString` | 4 / 0 | `BOOLEAN` |
| [easy simpleMath](ports-12.md#node-119) | `easy simpleMath` | 1 / 3 | `INT` · `FLOAT` · `BOOLEAN` |
| [easy simpleMathDual](ports-12.md#node-120) | `easy simpleMathDual` | 2 / 4 | `INT` · `FLOAT` |

<a name="group-12"></a>

### EasyUse/Logic/Switch

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy imageSwitch](ports-13.md#node-121) | `easy imageSwitch` | 3 / 0 | `IMAGE` |
| [easy textSwitch](ports-13.md#node-122) | `easy textSwitch` | 1 / 2 | `STRING` |

<a name="group-13"></a>

### EasyUse/Logic/Type

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy boolean](ports-13.md#node-123) | `easy boolean` | 1 / 0 | `BOOLEAN` |
| [easy float](ports-13.md#node-124) | `easy float` | 1 / 0 | `FLOAT` |
| [easy int](ports-13.md#node-125) | `easy int` | 1 / 0 | `INT` |
| [easy rangeFloat](ports-13.md#node-126) | `easy rangeFloat` | 6 / 0 | `FLOAT` · `INT` |
| [easy rangeInt](ports-13.md#node-127) | `easy rangeInt` | 6 / 0 | `INT` |
| [easy string](ports-13.md#node-128) | `easy string` | 1 / 0 | `STRING` |

<a name="group-14"></a>

### EasyUse/Logic/While Loop

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [While Loop End](ports-13.md#node-129) | `easy whileLoopEnd` | 2 / 20 | `*` |
| [While Loop Start](ports-13.md#node-130) | `easy whileLoopStart` | 1 / 20 | `FLOW_CONTROL` · `*` |

<a name="group-15"></a>

### EasyUse/Pipe

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Pipe -&gt; BasicPipe](ports-14.md#node-131) | `easy pipeToBasicPipe` | 1 / 0 | `BASIC_PIPE` |
| [Pipe Batch Index](ports-14.md#node-132) | `easy pipeBatchIndex` | 3 / 0 | `PIPE_LINE` |
| [Pipe Edit](ports-14.md#node-133) | `easy pipeEdit` | 14 / 8 | `PIPE_LINE` · `MODEL` · `CONDITIONING` … |
| [Pipe Edit Prompt](ports-14.md#node-134) | `easy pipeEditPrompt` | 3 / 0 | `PIPE_LINE` |
| [Pipe In](ports-14.md#node-135) | `easy pipeIn` | 0 / 9 | `PIPE_LINE` |
| [Pipe Out](ports-14.md#node-136) | `easy pipeOut` | 1 / 0 | `PIPE_LINE` · `MODEL` · `CONDITIONING` … |
| [XY Plot](ports-14.md#node-137) | `easy XYPlot` | 7 / 1 | `PIPE_LINE` |
| [XY Plot Advanced](ports-14.md#node-138) | `easy XYPlotAdvanced` | 4 / 3 | `PIPE_LINE` |

<a name="group-16"></a>

### EasyUse/PreSampling

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [DynamicThresholdingFull](ports-14.md#node-139) | `dynamicThresholdingFull` | 12 / 0 | `MODEL` |
| [PreSampling](ports-14.md#node-140) | `easy preSampling` | 7 / 2 | `PIPE_LINE` |
| [PreSampling (Advanced)](ports-15.md#node-141) | `easy preSamplingAdvanced` | 10 / 2 | `PIPE_LINE` |
| [PreSampling (Cascade)](ports-15.md#node-142) | `easy preSamplingCascade` | 9 / 2 | `PIPE_LINE` |
| [PreSampling (Custom)](ports-15.md#node-143) | `easy preSamplingCustom` | 18 / 4 | `PIPE_LINE` |
| [PreSampling (DynamicCFG)](ports-15.md#node-144) | `easy preSamplingDynamicCFG` | 9 / 2 | `PIPE_LINE` |
| [PreSampling (LayerDiffuse ADDTL)](ports-15.md#node-145) | `easy preSamplingLayerDiffusionADDTL` | 4 / 3 | `PIPE_LINE` |
| [PreSampling (LayerDiffuse)](ports-15.md#node-146) | `easy preSamplingLayerDiffusion` | 9 / 3 | `PIPE_LINE` |
| [PreSampling (NoiseIn)](ports-15.md#node-147) | `easy preSamplingNoiseIn` | 8 / 2 | `PIPE_LINE` |
| [PreSampling (SDTurbo)](ports-15.md#node-148) | `easy preSamplingSdTurbo` | 14 / 0 | `PIPE_LINE` |

<a name="group-17"></a>

### EasyUse/Prompt

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [easy multiAngle](ports-15.md#node-149) | `easy multiAngle` | 0 / 1 | `STRING` · `EASY_MULTI_ANGLE` |
| [easy negative](ports-15.md#node-150) | `easy negative` | 1 / 0 | `STRING` |
| [easy portraitMaster](ports-16.md#node-151) | `easy portraitMaster` | 40 / 0 | `STRING` |
| [easy positive](ports-16.md#node-152) | `easy positive` | 1 / 0 | `STRING` |
| [easy prompt](ports-16.md#node-153) | `easy prompt` | 8 / 0 | `STRING` |
| [easy promptAwait](ports-16.md#node-154) | `easy promptAwait` | 3 / 1 | `*` · `STRING` · `BOOLEAN` … |
| [easy promptConcat](ports-16.md#node-155) | `easy promptConcat` | 0 / 3 | `STRING` |
| [easy promptLine](ports-16.md#node-156) | `easy promptLine` | 4 / 0 | `STRING` · `COMBO` |
| [easy promptList](ports-16.md#node-157) | `easy promptList` | 5 / 1 | `LIST` · `STRING` |
| [easy promptReplace](ports-16.md#node-158) | `easy promptReplace` | 1 / 6 | `STRING` |
| [easy stylesSelector](ports-16.md#node-159) | `easy stylesSelector` | 1 / 3 | `STRING` |
| [easy wildcards](ports-16.md#node-160) | `easy wildcards` | 5 / 0 | `STRING` |
| [easy wildcardsMatrix](ports-17.md#node-161) | `easy wildcardsMatrix` | 4 / 1 | `STRING` · `INT` |

<a name="group-18"></a>

### EasyUse/Sampler

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [EasyCascadeKsampler](ports-17.md#node-162) | `easy cascadeKSampler` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyCascadeKsampler (Full)](ports-17.md#node-163) | `easy fullCascadeKSampler` | 12 / 3 | `PIPE_LINE` · `MODEL` · `LATENT` |
| [EasyKSampler](ports-17.md#node-164) | `easy kSampler` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyKSampler (Custom)](ports-17.md#node-165) | `easy kSamplerCustom` | 4 / 1 | `PIPE_LINE` · `LATENT` · `IMAGE` |
| [EasyKsampler (Downscale Unet)](ports-17.md#node-166) | `easy kSamplerDownscaleUnet` | 12 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyKSampler (Full)](ports-17.md#node-167) | `easy fullkSampler` | 9 / 9 | `PIPE_LINE` · `IMAGE` · `MODEL` … |
| [EasyKSampler (Inpainting)](ports-17.md#node-168) | `easy kSamplerInpainting` | 6 / 2 | `PIPE_LINE` · `IMAGE` · `VAE` |
| [EasyKSampler (LayerDiffuse)](ports-17.md#node-169) | `easy kSamplerLayerDiffusion` | 4 / 1 | `PIPE_LINE` · `IMAGE` · `MASK` |
| [EasyKSampler (SDTurbo)](ports-17.md#node-170) | `easy kSamplerSDTurbo` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyKSampler (Tiled Decode)](ports-18.md#node-171) | `easy kSamplerTiled` | 5 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyUnSampler](ports-18.md#node-172) | `easy unSampler` | 6 / 5 | `PIPE_LINE` · `LATENT` |

<a name="group-19"></a>

### EasyUse/Seed

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [EasyGlobalSeed](ports-18.md#node-173) | `easy globalSeed` | 4 / 0 | Output node |
| [EasySeed](ports-18.md#node-174) | `easy seed` | 1 / 0 | `INT` |
| [EasySeedList](ports-18.md#node-175) | `easy seedList` | 5 / 0 | `INT` |

<a name="group-20"></a>

### EasyUse/Segmentation

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Human Segmentation](ports-18.md#node-176) | `easy humanSegmentation` | 5 / 0 | `IMAGE` · `MASK` · `BBOX` |

<a name="group-21"></a>

### EasyUse/Util

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Ckpt Names](ports-18.md#node-177) | `easy ckptNames` | 1 / 0 | `*` |
| [ControlNet Names](ports-18.md#node-178) | `easy controlnetNames` | 1 / 0 | `*` |
| [Easy Slider Control](ports-18.md#node-179) | `easy sliderControl` | 2 / 0 | `STRING` |
| [Lora Names](ports-18.md#node-180) | `easy loraNames` | 1 / 0 | `*` |
| [Show Loader Settings Names](ports-19.md#node-181) | `easy showLoaderSettingsNames` | 1 / 0 | `STRING` |
| [Table Editor](ports-19.md#node-182) | `easy tableEditor` | 1 / 0 | `STRING` · `IMAGE` |

<a name="group-22"></a>

### EasyUse/XY Inputs

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [XY Inputs: CFG Scale //EasyUse](ports-19.md#node-183) | `easy XYInputs: CFG Scale` | 3 / 0 | `X_Y` |
| [XY Inputs: Checkpoint //EasyUse](ports-19.md#node-184) | `easy XYInputs: Checkpoint` | 32 / 1 | `X_Y` |
| [XY Inputs: Controlnet //EasyUse](ports-19.md#node-185) | `easy XYInputs: ControlNet` | 13 / 1 | `X_Y` |
| [XY Inputs: Denoise //EasyUse](ports-19.md#node-186) | `easy XYInputs: Denoise` | 3 / 0 | `X_Y` |
| [XY Inputs: Diffusion Model //EasyUse](ports-19.md#node-187) | `easy XYInputs: DiffusionModel` | 31 / 0 | `X_Y` |
| [XY Inputs: Flux Guidance //EasyUse](ports-19.md#node-188) | `easy XYInputs: FluxGuidance` | 3 / 0 | `X_Y` |
| [XY Inputs: Lora //EasyUse](ports-19.md#node-189) | `easy XYInputs: Lora` | 34 / 2 | `X_Y` |
| [XY Inputs: ModelMergeBlocks //EasyUse](ports-19.md#node-190) | `easy XYInputs: ModelMergeBlocks` | 5 / 0 | `X_Y` |
| [XY Inputs: NegCond //EasyUse](ports-20.md#node-191) | `easy XYInputs: NegativeCond` | 0 / 4 | `X_Y` |
| [XY Inputs: NegCondList //EasyUse](ports-20.md#node-192) | `easy XYInputs: NegativeCondList` | 1 / 0 | `X_Y` |
| [XY Inputs: PosCond //EasyUse](ports-20.md#node-193) | `easy XYInputs: PositiveCond` | 0 / 4 | `X_Y` |
| [XY Inputs: PosCondList //EasyUse](ports-20.md#node-194) | `easy XYInputs: PositiveCondList` | 1 / 0 | `X_Y` |
| [XY Inputs: PromptSR //EasyUse](ports-20.md#node-195) | `easy XYInputs: PromptSR` | 33 / 0 | `X_Y` |
| [XY Inputs: Sampler/Scheduler //EasyUse](ports-20.md#node-196) | `easy XYInputs: Sampler/Scheduler` | 62 / 0 | `X_Y` |
| [XY Inputs: Seeds++ Batch //EasyUse](ports-20.md#node-197) | `easy XYInputs: Seeds++ Batch` | 1 / 0 | `X_Y` |
| [XY Inputs: Steps //EasyUse](ports-20.md#node-198) | `easy XYInputs: Steps` | 8 / 0 | `X_Y` |

<a name="group-23"></a>

### EasyUse/🚫 Deprecated

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [If (🚫Deprecated)](ports-20.md#node-199) | `easy if` | 3 / 0 | `*` |
| [ImageToMask (🚫Deprecated)](ports-20.md#node-200) | `easy imageToMask` | 2 / 0 | `MASK` |
| [InjectNoiseToLatent (🚫Deprecated)](ports-21.md#node-201) | `easy injectNoiseToLatent` | 3 / 7 | `LATENT` |
| [LatentCompositeMaskedWithCond (🚫Deprecated)](ports-21.md#node-202) | `easy latentCompositeMaskedWithCond` | 7 / 0 | `PIPE_LINE` · `LATENT` · `CONDITIONING` |
| [LatentNoisy (🚫Deprecated)](ports-21.md#node-203) | `easy latentNoisy` | 7 / 3 | `PIPE_LINE` · `LATENT` · `FLOAT` |
| [PoseEditor (🚫Deprecated)](ports-21.md#node-204) | `easy poseEditor` | 1 / 0 | No outputs |
| [SaveImageLazy (🚫Deprecated)](ports-21.md#node-205) | `easy saveImageLazy` | 3 / 0 | `IMAGE` |
| [SaveTextLazy (🚫Deprecated)](ports-21.md#node-206) | `easy saveTextLazy` | 5 / 1 | `STRING` · `IMAGE` |
| [Show Spent Time (🚫Deprecated)](ports-21.md#node-207) | `easy showSpentTime` | 1 / 0 | Output node |
| [ShowAnythingLazy (🚫Deprecated)](ports-21.md#node-208) | `easy showAnythingLazy` | 0 / 1 | `*` |
| [StableDiffusion3API (🚫Deprecated)](ports-21.md#node-209) | `easy stableDiffusion3API` | 6 / 1 | `IMAGE` |

<a name="group-24"></a>

### image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Load Images For Loop](ports-21.md#node-210) | `easy loadImagesForLoop` | 1 / 4 | `FLOW_CONTROL` · `INT` · `IMAGE` … |
