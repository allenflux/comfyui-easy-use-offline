<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="Easy Use · 用双轴网格对比采样步数与引导强度"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/021-easy-integer-add.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

组织模型加载、提示词、采样与批量参数对比。用 XY Plot 将采样器、步数、CFG 或 LoRA 设为对照轴，可以在同一张网格图中比较参数变化。

## 使用示例

![固定提示词与种子 → 横轴设置采样步数 → 纵轴设置引导强度 → 对照网格中的成图](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.4.8**　·　**210** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-easy-use-offline@1.4.8 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **JoyCaption2 (BizyAIR)**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [JoyCaption2 (BizyAIR)](docs-cn/ports-01.md#node-1) | `easy joyCaption2API` | 9 / 1 | `STRING` |
| [JoyCaption3 (BizyAIR)](docs-cn/ports-01.md#node-2) | `easy joyCaption3API` | 9 / 1 | `STRING` |
| [Easy Apply CnetStack](docs-cn/ports-01.md#node-3) | `easy controlnetStackApply` | 2 / 0 | `PIPE_LINE` |
| [Easy Apply ICLight](docs-cn/ports-01.md#node-4) | `easy icLightApply` | 7 / 0 | `MODEL` · `IMAGE` |
| [Easy Apply InstantID](docs-cn/ports-01.md#node-5) | `easy instantIDApply` | 11 / 3 | `PIPE_LINE` · `MODEL` · `CONDITIONING` |
| [Easy Apply InstantID (Advanced)](docs-cn/ports-01.md#node-6) | `easy instantIDApplyADV` | 11 / 5 | `PIPE_LINE` · `MODEL` · `CONDITIONING` |
| [Easy Apply IPAdapter](docs-cn/ports-01.md#node-7) | `easy ipadapterApply` | 11 / 2 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (Advanced)](docs-cn/ports-01.md#node-8) | `easy ipadapterApplyADV` | 16 / 5 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (Embeds)](docs-cn/ports-01.md#node-9) | `easy ipadapterApplyEmbeds` | 9 / 2 | `MODEL` · `IPADAPTER` |
| [Easy Apply IPAdapter (Encoder)](docs-cn/ports-01.md#node-10) | `easy ipadapterApplyEncoder` | 5 / 15 | `MODEL` · `CLIP_VISION` · `IPADAPTER` … |
| [Easy Apply IPAdapter (FaceID Kolors)](docs-cn/ports-02.md#node-11) | `easy ipadapterApplyFaceIDKolors` | 17 / 4 | `MODEL` · `IMAGE` · `MASK` … |
| [Easy Apply IPAdapter (From Params)](docs-cn/ports-02.md#node-12) | `easy ipadapterApplyFromParams` | 6 / 2 | `MODEL` · `IPADAPTER` |
| [Easy Apply IPAdapter (Regional)](docs-cn/ports-02.md#node-13) | `easy ipadapterApplyRegional` | 9 / 2 | `PIPE_LINE` · `IPADAPTER_PARAMS` · `CONDITIONING` |
| [Easy Apply IPAdapter (StyleComposition)](docs-cn/ports-02.md#node-14) | `easy ipadapterStyleComposition` | 11 / 5 | `MODEL` · `IPADAPTER` |
| [Easy Apply LoraPrompt](docs-cn/ports-02.md#node-15) | `easy loraPromptApply` | 3 / 1 | `MODEL` · `CLIP` · `STRING` |
| [Easy Apply LoraStack](docs-cn/ports-02.md#node-16) | `easy loraStackApply` | 2 / 1 | `MODEL` · `CLIP` |
| [Easy Apply PuLID](docs-cn/ports-02.md#node-17) | `easy pulIDApply` | 8 / 1 | `MODEL` |
| [Easy Apply PuLID (Advanced)](docs-cn/ports-02.md#node-18) | `easy pulIDApplyADV` | 10 / 1 | `MODEL` |
| [Easy Apply StyleAlign](docs-cn/ports-02.md#node-19) | `easy styleAlignedBatchAlign` | 4 / 0 | `MODEL` |
| [DetailerFix](docs-cn/ports-02.md#node-20) | `easy detailerFix` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [HiresFix](docs-cn/ports-03.md#node-21) | `easy hiresFix` | 12 / 3 | `PIPE_LINE` · `IMAGE` · `LATENT` |
| [PreDetailerFix](docs-cn/ports-03.md#node-22) | `easy preDetailerFix` | 16 / 3 | `PIPE_LINE` |
| [preMaskDetailerFix](docs-cn/ports-03.md#node-23) | `easy preMaskDetailerFix` | 18 / 3 | `PIPE_LINE` |
| [SAMLoader (Pipe)](docs-cn/ports-03.md#node-24) | `easy samLoaderPipe` | 8 / 0 | `PIPE_LINE` |
| [UltralyticsDetector (Pipe)](docs-cn/ports-03.md#node-25) | `easy ultralyticsDetectorPipe` | 4 / 0 | `PIPE_LINE` |
| [Image Batch To Image List](docs-cn/ports-03.md#node-26) | `easy imageBatchToImageList` | 1 / 0 | `IMAGE` |
| [Image Chooser](docs-cn/ports-03.md#node-27) | `easy imageChooser` | 2 / 1 | `IMAGE` |
| [Image Color Match](docs-cn/ports-03.md#node-28) | `easy imageColorMatch` | 5 / 0 | `IMAGE` |
| [Image Detail Transfer](docs-cn/ports-03.md#node-29) | `easy imageDetailTransfer` | 7 / 1 | `IMAGE` |
| [Image List To Image Batch](docs-cn/ports-03.md#node-30) | `easy imageListToImageBatch` | 1 / 0 | `IMAGE` |
| [Image Remove Bg](docs-cn/ports-04.md#node-31) | `easy imageRemBg` | 4 / 3 | `IMAGE` · `MASK` |
| [Image Scale Down](docs-cn/ports-04.md#node-32) | `easy imageScaleDown` | 4 / 0 | `IMAGE` |
| [Image Scale Down By](docs-cn/ports-04.md#node-33) | `easy imageScaleDownBy` | 2 / 0 | `IMAGE` |
| [Image Scale Down To Size](docs-cn/ports-04.md#node-34) | `easy imageScaleDownToSize` | 3 / 0 | `IMAGE` |
| [Image To Base64](docs-cn/ports-04.md#node-35) | `easy imageToBase64` | 1 / 0 | `STRING` |
| [Image To Prompt](docs-cn/ports-04.md#node-36) | `easy imageInterrogator` | 3 / 0 | `STRING` |
| [imageConcat](docs-cn/ports-04.md#node-37) | `easy imageConcat` | 4 / 0 | `IMAGE` |
| [ImageCount](docs-cn/ports-04.md#node-38) | `easy imageCount` | 1 / 0 | `INT` |
| [imageCropFromMask](docs-cn/ports-04.md#node-39) | `easy imageCropFromMask` | 5 / 0 | `IMAGE` · `MASK` · `BBOX` |
| [ImageInsetCrop](docs-cn/ports-04.md#node-40) | `easy imageInsetCrop` | 6 / 0 | `IMAGE` |
| [ImagePixelPerfect](docs-cn/ports-05.md#node-41) | `easy imagePixelPerfect` | 2 / 0 | `INT` |
| [ImageRatio](docs-cn/ports-05.md#node-42) | `easy imageRatio` | 1 / 0 | `INT` · `FLOAT` |
| [ImageScaleToNormPixels](docs-cn/ports-05.md#node-43) | `easy imageScaleToNormPixels` | 3 / 0 | `IMAGE` |
| [imagesCountInDirectory](docs-cn/ports-05.md#node-44) | `easy imagesCountInDirectory` | 3 / 0 | `INT` |
| [ImageSize](docs-cn/ports-05.md#node-45) | `easy imageSize` | 1 / 0 | `INT` |
| [ImageSize (LongerSide)](docs-cn/ports-05.md#node-46) | `easy imageSizeByLongerSide` | 1 / 0 | `INT` |
| [ImageSize (Side)](docs-cn/ports-05.md#node-47) | `easy imageSizeBySide` | 2 / 0 | `INT` |
| [imageSplitGrid](docs-cn/ports-05.md#node-48) | `easy imageSplitGrid` | 3 / 0 | `IMAGE` |
| [imageSplitList](docs-cn/ports-05.md#node-49) | `easy imageSplitList` | 1 / 0 | `IMAGE` |
| [imageSplitTiles](docs-cn/ports-05.md#node-50) | `easy imageSplitTiles` | 5 / 1 | `IMAGE` · `MASK` · `OVERLAP` … |
| [imagesSplitImage](docs-cn/ports-06.md#node-51) | `easy imagesSplitImage` | 1 / 0 | `IMAGE` |
| [imageTilesFromBatch](docs-cn/ports-06.md#node-52) | `easy imageTilesFromBatch` | 4 / 0 | `IMAGE` · `MASK` · `INT` |
| [imageUncropFromBBOX](docs-cn/ports-06.md#node-53) | `easy imageUncropFromBBOX` | 5 / 1 | `IMAGE` |
| [JoinImageBatch](docs-cn/ports-06.md#node-54) | `easy joinImageBatch` | 2 / 0 | `IMAGE` |
| [Make Image For ICLora](docs-cn/ports-06.md#node-55) | `easy makeImageForICLora` | 4 / 3 | `IMAGE` · `MASK` · `INT` |
| [Remove Local Image](docs-cn/ports-06.md#node-56) | `easy removeLocalImage` | 2 / 0 | 执行终点 |
| [Save Image (Simple)](docs-cn/ports-06.md#node-57) | `easy imageSave` | 3 / 0 | 执行终点 |
| [Load Image (Base64)](docs-cn/ports-06.md#node-58) | `easy loadImageBase64` | 3 / 0 | `IMAGE` · `MASK` |
| [Easy Apply BrushNet](docs-cn/ports-06.md#node-59) | `easy applyBrushNet` | 8 / 0 | `PIPE_LINE` |
| [Easy Apply Fooocus Inpaint](docs-cn/ports-06.md#node-60) | `easy applyFooocusInpaint` | 4 / 0 | `MODEL` |
| [Easy Apply Inpaint](docs-cn/ports-07.md#node-61) | `easy applyInpaint` | 12 / 1 | `PIPE_LINE` |
| [Easy Apply PowerPaint](docs-cn/ports-07.md#node-62) | `easy applyPowerPaint` | 12 / 0 | `PIPE_LINE` |
| [EasyCascadeLoader](docs-cn/ports-07.md#node-63) | `easy cascadeLoader` | 14 / 1 | `PIPE_LINE` · `MODEL` · `LATENT` … |
| [EasyControlnet](docs-cn/ports-07.md#node-64) | `easy controlnetLoader` | 3 / 3 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnet (Advanced)](docs-cn/ports-07.md#node-65) | `easy controlnetLoaderADV` | 3 / 5 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnet++](docs-cn/ports-07.md#node-66) | `easy controlnetLoader++` | 3 / 6 | `PIPE_LINE` · `CONDITIONING` |
| [EasyControlnetStack](docs-cn/ports-07.md#node-67) | `easy controlnetStack` | 3 / 19 | `CONTROL_NET_STACK` |
| [EasyDiffusionModelLoader](docs-cn/ports-07.md#node-68) | `easy diffusionModelLoader` | 9 / 3 | `PIPE_LINE` · `MODEL` · `VAE` … |
| [EasyLLLite](docs-cn/ports-07.md#node-69) | `easy LLLiteLoader` | 7 / 0 | `MODEL` |
| [EasyLoader (A1111)](docs-cn/ports-07.md#node-70) | `easy a1111Loader` | 12 / 3 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Comfy)](docs-cn/ports-08.md#node-71) | `easy comfyLoader` | 12 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Flux)](docs-cn/ports-08.md#node-72) | `easy fluxLoader` | 10 / 5 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Full)](docs-cn/ports-08.md#node-73) | `easy fullLoader` | 17 / 6 | `PIPE_LINE` · `MODEL` · `VAE` … |
| [EasyLoader (HunyuanDiT)](docs-cn/ports-08.md#node-74) | `easy hunyuanDiTLoader` | 11 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Kolors)](docs-cn/ports-08.md#node-75) | `easy kolorsLoader` | 12 / 4 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Mochi)](docs-cn/ports-08.md#node-76) | `easy mochiLoader` | 9 / 3 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (PixArt)](docs-cn/ports-08.md#node-77) | `easy pixArtLoader` | 17 / 1 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (SV3D)](docs-cn/ports-08.md#node-78) | `easy sv3dLoader` | 8 / 1 | `PIPE_LINE` · `MODEL` · `STRING` |
| [EasyLoader (SVD)](docs-cn/ports-08.md#node-79) | `easy svdLoader` | 11 / 2 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoader (Zero123)](docs-cn/ports-08.md#node-80) | `easy zero123Loader` | 8 / 0 | `PIPE_LINE` · `MODEL` · `VAE` |
| [EasyLoraStack](docs-cn/ports-09.md#node-81) | `easy loraStack` | 3 / 41 | `LORA_STACK` |
| [EasyLoraSwitcher](docs-cn/ports-09.md#node-82) | `easy loraSwitcher` | 4 / 51 | `LORA_STACK` · `*` |
| [easy ab](docs-cn/ports-09.md#node-83) | `easy ab` | 2 / 0 | `*` |
| [easy anythingInversedSwitch](docs-cn/ports-09.md#node-84) | `easy anythingInversedSwitch` | 2 / 0 | `*` |
| [easy batchAnything](docs-cn/ports-09.md#node-85) | `easy batchAnything` | 2 / 0 | `*` |
| [easy blocker](docs-cn/ports-09.md#node-86) | `easy blocker` | 2 / 0 | `*` |
| [easy cleanGpuUsed](docs-cn/ports-09.md#node-87) | `easy cleanGpuUsed` | 1 / 0 | `*` |
| [easy clearCacheAll](docs-cn/ports-09.md#node-88) | `easy clearCacheAll` | 1 / 0 | `*` |
| [easy clearCacheKey](docs-cn/ports-09.md#node-89) | `easy clearCacheKey` | 2 / 0 | `*` |
| [easy convertAnything](docs-cn/ports-09.md#node-90) | `easy convertAnything` | 2 / 0 | `*` |
| [easy ifElse](docs-cn/ports-10.md#node-91) | `easy ifElse` | 3 / 0 | `*` |
| [easy indexAnything](docs-cn/ports-10.md#node-92) | `easy indexAnything` | 2 / 0 | `*` |
| [easy isFileExist](docs-cn/ports-10.md#node-93) | `easy isFileExist` | 3 / 0 | `BOOLEAN` |
| [easy isMaskEmpty](docs-cn/ports-10.md#node-94) | `easy isMaskEmpty` | 1 / 0 | `BOOLEAN` |
| [easy isNone](docs-cn/ports-10.md#node-95) | `easy isNone` | 1 / 0 | `BOOLEAN` |
| [easy isSDXL](docs-cn/ports-10.md#node-96) | `easy isSDXL` | 0 / 2 | `BOOLEAN` |
| [easy lengthAnything](docs-cn/ports-10.md#node-97) | `easy lengthAnything` | 1 / 0 | `INT` |
| [easy outputToList](docs-cn/ports-10.md#node-98) | `easy outputToList` | 1 / 0 | `*` |
| [easy PassOrNone](docs-cn/ports-10.md#node-99) | `easy PassOrNone` | 0 / 2 | `*` · `BOOLEAN` |
| [easy pixels](docs-cn/ports-10.md#node-100) | `easy pixels` | 5 / 0 | `INT` · `*` |
| [easy saveText](docs-cn/ports-11.md#node-101) | `easy saveText` | 5 / 1 | `STRING` · `IMAGE` |
| [easy showAnything](docs-cn/ports-11.md#node-102) | `easy showAnything` | 0 / 1 | `*` |
| [easy showTensorShape](docs-cn/ports-11.md#node-103) | `easy showTensorShape` | 1 / 0 | 执行终点 |
| [easy sleep](docs-cn/ports-11.md#node-104) | `easy sleep` | 2 / 0 | `*` |
| [easy stringJoinLines](docs-cn/ports-11.md#node-105) | `easy stringJoinLines` | 2 / 0 | `STRING` |
| [easy stringToFloatList](docs-cn/ports-11.md#node-106) | `easy stringToFloatList` | 1 / 0 | `FLOAT` |
| [easy stringToIntList](docs-cn/ports-11.md#node-107) | `easy stringToIntList` | 1 / 0 | `INT` |
| [easy xyAny](docs-cn/ports-11.md#node-108) | `easy xyAny` | 3 / 0 | `*` |
| [For Loop End](docs-cn/ports-11.md#node-109) | `easy forLoopEnd` | 1 / 19 | `*` |
| [For Loop Start](docs-cn/ports-11.md#node-110) | `easy forLoopStart` | 1 / 19 | `FLOW_CONTROL` · `INT` · `*` |
| [easy anythingIndexSwitch](docs-cn/ports-12.md#node-111) | `easy anythingIndexSwitch` | 1 / 20 | `*` |
| [easy conditioningIndexSwitch](docs-cn/ports-12.md#node-112) | `easy conditioningIndexSwitch` | 1 / 20 | `CONDITIONING` |
| [easy imageIndexSwitch](docs-cn/ports-12.md#node-113) | `easy imageIndexSwitch` | 1 / 20 | `IMAGE` |
| [easy textIndexSwitch](docs-cn/ports-12.md#node-114) | `easy textIndexSwitch` | 1 / 20 | `STRING` |
| [easy compare](docs-cn/ports-12.md#node-115) | `easy compare` | 0 / 3 | `BOOLEAN` |
| [easy mathFloat](docs-cn/ports-12.md#node-116) | `easy mathFloat` | 3 / 0 | `FLOAT` |
| [easy mathInt](docs-cn/ports-12.md#node-117) | `easy mathInt` | 3 / 0 | `INT` |
| [easy mathString](docs-cn/ports-12.md#node-118) | `easy mathString` | 4 / 0 | `BOOLEAN` |
| [easy simpleMath](docs-cn/ports-12.md#node-119) | `easy simpleMath` | 1 / 3 | `INT` · `FLOAT` · `BOOLEAN` |
| [easy simpleMathDual](docs-cn/ports-12.md#node-120) | `easy simpleMathDual` | 2 / 4 | `INT` · `FLOAT` |
| [easy imageSwitch](docs-cn/ports-13.md#node-121) | `easy imageSwitch` | 3 / 0 | `IMAGE` |
| [easy textSwitch](docs-cn/ports-13.md#node-122) | `easy textSwitch` | 1 / 2 | `STRING` |
| [easy boolean](docs-cn/ports-13.md#node-123) | `easy boolean` | 1 / 0 | `BOOLEAN` |
| [easy float](docs-cn/ports-13.md#node-124) | `easy float` | 1 / 0 | `FLOAT` |
| [easy int](docs-cn/ports-13.md#node-125) | `easy int` | 1 / 0 | `INT` |
| [easy rangeFloat](docs-cn/ports-13.md#node-126) | `easy rangeFloat` | 6 / 0 | `FLOAT` · `INT` |
| [easy rangeInt](docs-cn/ports-13.md#node-127) | `easy rangeInt` | 6 / 0 | `INT` |
| [easy string](docs-cn/ports-13.md#node-128) | `easy string` | 1 / 0 | `STRING` |
| [While Loop End](docs-cn/ports-13.md#node-129) | `easy whileLoopEnd` | 2 / 20 | `*` |
| [While Loop Start](docs-cn/ports-13.md#node-130) | `easy whileLoopStart` | 1 / 20 | `FLOW_CONTROL` · `*` |
| [Pipe -&gt; BasicPipe](docs-cn/ports-14.md#node-131) | `easy pipeToBasicPipe` | 1 / 0 | `BASIC_PIPE` |
| [Pipe Batch Index](docs-cn/ports-14.md#node-132) | `easy pipeBatchIndex` | 3 / 0 | `PIPE_LINE` |
| [Pipe Edit](docs-cn/ports-14.md#node-133) | `easy pipeEdit` | 14 / 8 | `PIPE_LINE` · `MODEL` · `CONDITIONING` … |
| [Pipe Edit Prompt](docs-cn/ports-14.md#node-134) | `easy pipeEditPrompt` | 3 / 0 | `PIPE_LINE` |
| [Pipe In](docs-cn/ports-14.md#node-135) | `easy pipeIn` | 0 / 9 | `PIPE_LINE` |
| [Pipe Out](docs-cn/ports-14.md#node-136) | `easy pipeOut` | 1 / 0 | `PIPE_LINE` · `MODEL` · `CONDITIONING` … |
| [XY Plot](docs-cn/ports-14.md#node-137) | `easy XYPlot` | 7 / 1 | `PIPE_LINE` |
| [XY Plot Advanced](docs-cn/ports-14.md#node-138) | `easy XYPlotAdvanced` | 4 / 3 | `PIPE_LINE` |
| [DynamicThresholdingFull](docs-cn/ports-14.md#node-139) | `dynamicThresholdingFull` | 12 / 0 | `MODEL` |
| [PreSampling](docs-cn/ports-14.md#node-140) | `easy preSampling` | 7 / 2 | `PIPE_LINE` |
| [PreSampling (Advanced)](docs-cn/ports-15.md#node-141) | `easy preSamplingAdvanced` | 10 / 2 | `PIPE_LINE` |
| [PreSampling (Cascade)](docs-cn/ports-15.md#node-142) | `easy preSamplingCascade` | 9 / 2 | `PIPE_LINE` |
| [PreSampling (Custom)](docs-cn/ports-15.md#node-143) | `easy preSamplingCustom` | 18 / 4 | `PIPE_LINE` |
| [PreSampling (DynamicCFG)](docs-cn/ports-15.md#node-144) | `easy preSamplingDynamicCFG` | 9 / 2 | `PIPE_LINE` |
| [PreSampling (LayerDiffuse ADDTL)](docs-cn/ports-15.md#node-145) | `easy preSamplingLayerDiffusionADDTL` | 4 / 3 | `PIPE_LINE` |
| [PreSampling (LayerDiffuse)](docs-cn/ports-15.md#node-146) | `easy preSamplingLayerDiffusion` | 9 / 3 | `PIPE_LINE` |
| [PreSampling (NoiseIn)](docs-cn/ports-15.md#node-147) | `easy preSamplingNoiseIn` | 8 / 2 | `PIPE_LINE` |
| [PreSampling (SDTurbo)](docs-cn/ports-15.md#node-148) | `easy preSamplingSdTurbo` | 14 / 0 | `PIPE_LINE` |
| [easy multiAngle](docs-cn/ports-15.md#node-149) | `easy multiAngle` | 0 / 1 | `STRING` · `EASY_MULTI_ANGLE` |
| [easy negative](docs-cn/ports-15.md#node-150) | `easy negative` | 1 / 0 | `STRING` |
| [easy portraitMaster](docs-cn/ports-16.md#node-151) | `easy portraitMaster` | 40 / 0 | `STRING` |
| [easy positive](docs-cn/ports-16.md#node-152) | `easy positive` | 1 / 0 | `STRING` |
| [easy prompt](docs-cn/ports-16.md#node-153) | `easy prompt` | 8 / 0 | `STRING` |
| [easy promptAwait](docs-cn/ports-16.md#node-154) | `easy promptAwait` | 3 / 1 | `*` · `STRING` · `BOOLEAN` … |
| [easy promptConcat](docs-cn/ports-16.md#node-155) | `easy promptConcat` | 0 / 3 | `STRING` |
| [easy promptLine](docs-cn/ports-16.md#node-156) | `easy promptLine` | 4 / 0 | `STRING` · `COMBO` |
| [easy promptList](docs-cn/ports-16.md#node-157) | `easy promptList` | 5 / 1 | `LIST` · `STRING` |
| [easy promptReplace](docs-cn/ports-16.md#node-158) | `easy promptReplace` | 1 / 6 | `STRING` |
| [easy stylesSelector](docs-cn/ports-16.md#node-159) | `easy stylesSelector` | 1 / 3 | `STRING` |
| [easy wildcards](docs-cn/ports-16.md#node-160) | `easy wildcards` | 5 / 0 | `STRING` |
| [easy wildcardsMatrix](docs-cn/ports-17.md#node-161) | `easy wildcardsMatrix` | 4 / 1 | `STRING` · `INT` |
| [EasyCascadeKsampler](docs-cn/ports-17.md#node-162) | `easy cascadeKSampler` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyCascadeKsampler (Full)](docs-cn/ports-17.md#node-163) | `easy fullCascadeKSampler` | 12 / 3 | `PIPE_LINE` · `MODEL` · `LATENT` |
| [EasyKSampler](docs-cn/ports-17.md#node-164) | `easy kSampler` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyKSampler (Custom)](docs-cn/ports-17.md#node-165) | `easy kSamplerCustom` | 4 / 1 | `PIPE_LINE` · `LATENT` · `IMAGE` |
| [EasyKsampler (Downscale Unet)](docs-cn/ports-17.md#node-166) | `easy kSamplerDownscaleUnet` | 12 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyKSampler (Full)](docs-cn/ports-17.md#node-167) | `easy fullkSampler` | 9 / 9 | `PIPE_LINE` · `IMAGE` · `MODEL` … |
| [EasyKSampler (Inpainting)](docs-cn/ports-17.md#node-168) | `easy kSamplerInpainting` | 6 / 2 | `PIPE_LINE` · `IMAGE` · `VAE` |
| [EasyKSampler (LayerDiffuse)](docs-cn/ports-17.md#node-169) | `easy kSamplerLayerDiffusion` | 4 / 1 | `PIPE_LINE` · `IMAGE` · `MASK` |
| [EasyKSampler (SDTurbo)](docs-cn/ports-17.md#node-170) | `easy kSamplerSDTurbo` | 4 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyKSampler (Tiled Decode)](docs-cn/ports-18.md#node-171) | `easy kSamplerTiled` | 5 / 1 | `PIPE_LINE` · `IMAGE` |
| [EasyUnSampler](docs-cn/ports-18.md#node-172) | `easy unSampler` | 6 / 5 | `PIPE_LINE` · `LATENT` |
| [EasyGlobalSeed](docs-cn/ports-18.md#node-173) | `easy globalSeed` | 4 / 0 | 执行终点 |
| [EasySeed](docs-cn/ports-18.md#node-174) | `easy seed` | 1 / 0 | `INT` |
| [EasySeedList](docs-cn/ports-18.md#node-175) | `easy seedList` | 5 / 0 | `INT` |
| [Human Segmentation](docs-cn/ports-18.md#node-176) | `easy humanSegmentation` | 5 / 0 | `IMAGE` · `MASK` · `BBOX` |
| [Ckpt Names](docs-cn/ports-18.md#node-177) | `easy ckptNames` | 1 / 0 | `*` |
| [ControlNet Names](docs-cn/ports-18.md#node-178) | `easy controlnetNames` | 1 / 0 | `*` |
| [Easy Slider Control](docs-cn/ports-18.md#node-179) | `easy sliderControl` | 2 / 0 | `STRING` |
| [Lora Names](docs-cn/ports-18.md#node-180) | `easy loraNames` | 1 / 0 | `*` |
| [Show Loader Settings Names](docs-cn/ports-19.md#node-181) | `easy showLoaderSettingsNames` | 1 / 0 | `STRING` |
| [Table Editor](docs-cn/ports-19.md#node-182) | `easy tableEditor` | 1 / 0 | `STRING` · `IMAGE` |
| [XY Inputs: CFG Scale //EasyUse](docs-cn/ports-19.md#node-183) | `easy XYInputs: CFG Scale` | 3 / 0 | `X_Y` |
| [XY Inputs: Checkpoint //EasyUse](docs-cn/ports-19.md#node-184) | `easy XYInputs: Checkpoint` | 32 / 1 | `X_Y` |
| [XY Inputs: Controlnet //EasyUse](docs-cn/ports-19.md#node-185) | `easy XYInputs: ControlNet` | 13 / 1 | `X_Y` |
| [XY Inputs: Denoise //EasyUse](docs-cn/ports-19.md#node-186) | `easy XYInputs: Denoise` | 3 / 0 | `X_Y` |
| [XY Inputs: Diffusion Model //EasyUse](docs-cn/ports-19.md#node-187) | `easy XYInputs: DiffusionModel` | 31 / 0 | `X_Y` |
| [XY Inputs: Flux Guidance //EasyUse](docs-cn/ports-19.md#node-188) | `easy XYInputs: FluxGuidance` | 3 / 0 | `X_Y` |
| [XY Inputs: Lora //EasyUse](docs-cn/ports-19.md#node-189) | `easy XYInputs: Lora` | 34 / 2 | `X_Y` |
| [XY Inputs: ModelMergeBlocks //EasyUse](docs-cn/ports-19.md#node-190) | `easy XYInputs: ModelMergeBlocks` | 5 / 0 | `X_Y` |
| [XY Inputs: NegCond //EasyUse](docs-cn/ports-20.md#node-191) | `easy XYInputs: NegativeCond` | 0 / 4 | `X_Y` |
| [XY Inputs: NegCondList //EasyUse](docs-cn/ports-20.md#node-192) | `easy XYInputs: NegativeCondList` | 1 / 0 | `X_Y` |
| [XY Inputs: PosCond //EasyUse](docs-cn/ports-20.md#node-193) | `easy XYInputs: PositiveCond` | 0 / 4 | `X_Y` |
| [XY Inputs: PosCondList //EasyUse](docs-cn/ports-20.md#node-194) | `easy XYInputs: PositiveCondList` | 1 / 0 | `X_Y` |
| [XY Inputs: PromptSR //EasyUse](docs-cn/ports-20.md#node-195) | `easy XYInputs: PromptSR` | 33 / 0 | `X_Y` |
| [XY Inputs: Sampler/Scheduler //EasyUse](docs-cn/ports-20.md#node-196) | `easy XYInputs: Sampler/Scheduler` | 62 / 0 | `X_Y` |
| [XY Inputs: Seeds++ Batch //EasyUse](docs-cn/ports-20.md#node-197) | `easy XYInputs: Seeds++ Batch` | 1 / 0 | `X_Y` |
| [XY Inputs: Steps //EasyUse](docs-cn/ports-20.md#node-198) | `easy XYInputs: Steps` | 8 / 0 | `X_Y` |
| [If (🚫Deprecated)](docs-cn/ports-20.md#node-199) | `easy if` | 3 / 0 | `*` |
| [ImageToMask (🚫Deprecated)](docs-cn/ports-20.md#node-200) | `easy imageToMask` | 2 / 0 | `MASK` |
| [InjectNoiseToLatent (🚫Deprecated)](docs-cn/ports-21.md#node-201) | `easy injectNoiseToLatent` | 3 / 7 | `LATENT` |
| [LatentCompositeMaskedWithCond (🚫Deprecated)](docs-cn/ports-21.md#node-202) | `easy latentCompositeMaskedWithCond` | 7 / 0 | `PIPE_LINE` · `LATENT` · `CONDITIONING` |
| [LatentNoisy (🚫Deprecated)](docs-cn/ports-21.md#node-203) | `easy latentNoisy` | 7 / 3 | `PIPE_LINE` · `LATENT` · `FLOAT` |
| [PoseEditor (🚫Deprecated)](docs-cn/ports-21.md#node-204) | `easy poseEditor` | 1 / 0 | 无输出端口 |
| [SaveImageLazy (🚫Deprecated)](docs-cn/ports-21.md#node-205) | `easy saveImageLazy` | 3 / 0 | `IMAGE` |
| [SaveTextLazy (🚫Deprecated)](docs-cn/ports-21.md#node-206) | `easy saveTextLazy` | 5 / 1 | `STRING` · `IMAGE` |
| [Show Spent Time (🚫Deprecated)](docs-cn/ports-21.md#node-207) | `easy showSpentTime` | 1 / 0 | 执行终点 |
| [ShowAnythingLazy (🚫Deprecated)](docs-cn/ports-21.md#node-208) | `easy showAnythingLazy` | 0 / 1 | `*` |
| [StableDiffusion3API (🚫Deprecated)](docs-cn/ports-21.md#node-209) | `easy stableDiffusion3API` | 6 / 1 | `IMAGE` |
| [Load Images For Loop](docs-cn/ports-21.md#node-210) | `easy loadImagesForLoop` | 1 / 4 | `FLOW_CONTROL` · `INT` · `IMAGE` … |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-easy-use-offline

Offline-ready, memory-guarded repackaging of [ComfyUI-Easy-Use](https://github.com/yolain/ComfyUI-Easy-Use) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`86` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `2` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `13` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `1` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: ComfyUI-Easy-Use-Frontend/src/composable/model.js, web_version/v1/js/common/model.js, web_version/v2/assets/extensions-ClLljgcb.js; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: color_matcher.


</details>
