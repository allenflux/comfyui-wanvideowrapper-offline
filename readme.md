<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="WanVideoWrapper · 提取上一段的结尾帧，续写视频"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/113-float-schedule.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

围绕 Wan 视频模型组织权重加载、图像与音频条件、采样调度和视频解码。可从上一段提取续写帧，或将姿态、面部与语音特征接入相应的动画流程。

## 使用示例

![载入上一段视频 → 提取结尾帧作为参考 → 编码续写条件 → 采样解码下一段](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.4.13**　·　**143** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-wanvideowrapper-offline@1.4.13 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Face Mask From Pose Keypoints**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Face Mask From Pose Keypoints](docs-cn/ports-01.md#node-1) | `FaceMaskFromPoseKeypoints` | 2 / 0 | `MASK` |
| [Draw Gaussian Noise On Image](docs-cn/ports-01.md#node-2) | `DrawGaussianNoiseOnImage` | 2 / 2 | `IMAGE` |
| [(Down)load Wav2Vec Model](docs-cn/ports-01.md#node-3) | `DownloadAndLoadWav2VecModel` | 3 / 0 | `WAV2VECMODEL` |
| [(Download)Load NLF Model](docs-cn/ports-01.md#node-4) | `DownloadAndLoadNLFModel` | 1 / 1 | `NLFMODEL` |
| [Create CFG Schedule Float List](docs-cn/ports-01.md#node-5) | `CreateCFGScheduleFloatList` | 6 / 0 | `FLOAT` |
| [Create Schedule Float List](docs-cn/ports-01.md#node-6) | `CreateScheduleFloatList` | 7 / 0 | `FLOAT` |
| [Draw ArcFace Landmarks](docs-cn/ports-01.md#node-7) | `DrawArcFaceLandmarks` | 2 / 1 | `IMAGE` |
| [Draw NLF Poses](docs-cn/ports-01.md#node-8) | `DrawNLFPoses` | 3 / 3 | `IMAGE` |
| [Dummy Comfy Wan Model Object](docs-cn/ports-01.md#node-9) | `DummyComfyWanModelObject` | 1 / 0 | `MODEL` |
| [Extract Start Frames For Continuations](docs-cn/ports-01.md#node-10) | `ExtractStartFramesForContinuations` | 2 / 0 | `IMAGE` |
| [FantasyTalking Model Loader](docs-cn/ports-02.md#node-11) | `FantasyTalkingModelLoader` | 2 / 0 | `FANTASYTALKINGMODEL` |
| [FantasyTalking Wav2Vec Embeds](docs-cn/ports-02.md#node-12) | `FantasyTalkingWav2VecEmbeds` | 7 / 0 | `FANTASYTALKING_EMBEDS` |
| [HuMo Embeds](docs-cn/ports-02.md#node-13) | `HuMoEmbeds` | 7 / 5 | `WANVIDIMAGE_EMBEDS` |
| [Load Lynx Resampler](docs-cn/ports-02.md#node-14) | `LoadLynxResampler` | 2 / 0 | `LYNXRESAMPLER` |
| [Load NLF Model](docs-cn/ports-02.md#node-15) | `LoadNLFModel` | 1 / 1 | `NLFMODEL` |
| [Load VQVAE](docs-cn/ports-02.md#node-16) | `LoadVQVAE` | 1 / 0 | `VQVAE` |
| [LongCat Avatar Whisper Embeds (v1.5)](docs-cn/ports-02.md#node-17) | `LongCatAvatarWhisperEmbeds` | 8 / 4 | `MULTITALK_EMBEDS` · `AUDIO` · `INT` |
| [Lynx Encode Face IP](docs-cn/ports-02.md#node-18) | `LynxEncodeFaceIP` | 2 / 0 | `LYNXIP` |
| [Lynx InsightFace Crop](docs-cn/ports-02.md#node-19) | `LynxInsightFaceCrop` | 1 / 0 | `IMAGE` |
| [Mocha Embeds](docs-cn/ports-02.md#node-20) | `MochaEmbeds` | 5 / 2 | `WANVIDIMAGE_EMBEDS` |
| [MTV Crafter Encode Poses](docs-cn/ports-03.md#node-21) | `MTVCrafterEncodePoses` | 2 / 0 | `MTVCRAFTERMOTION` · `NLFPRED` |
| [Multi/InfiniteTalk Model Loader](docs-cn/ports-03.md#node-22) | `MultiTalkModelLoader` | 1 / 0 | `MULTITALKMODEL` |
| [Multi/InfiniteTalk Wav2vec2 Embeds](docs-cn/ports-03.md#node-23) | `MultiTalkWav2VecEmbeds` | 8 / 6 | `MULTITALK_EMBEDS` · `AUDIO` · `INT` |
| [MultiTalk Silent Embeds](docs-cn/ports-03.md#node-24) | `MultiTalkSilentEmbeds` | 1 / 0 | `MULTITALK_EMBEDS` |
| [NLF Predict](docs-cn/ports-03.md#node-25) | `NLFPredict` | 2 / 1 | `NLFPRED` · `BBOX` |
| [Normalize Audio Loudness](docs-cn/ports-03.md#node-26) | `NormalizeAudioLoudness` | 2 / 0 | `AUDIO` |
| [Qwen Loader](docs-cn/ports-03.md#node-27) | `QwenLoader` | 3 / 0 | `QWENMODEL` |
| [ReCamMaster Pose Visualizer](docs-cn/ports-03.md#node-28) | `ReCamMasterPoseVisualizer` | 5 / 0 | `IMAGE` |
| [TextImageEncodeQwenVL](docs-cn/ports-03.md#node-29) | `TextImageEncodeQwenVL` | 2 / 1 | `QWENVL_EMBEDS` |
| [Wan Video Prompt Extender](docs-cn/ports-03.md#node-30) | `WanVideoPromptExtender` | 5 / 3 | `STRING` |
| [Wan Video Prompt Extender Select](docs-cn/ports-04.md#node-31) | `WanVideoPromptExtenderSelect` | 3 / 2 | `WANVIDEOPROMPTEXTENDER_ARGS` |
| [WanMove Native](docs-cn/ports-04.md#node-32) | `WanMove_native` | 2 / 1 | `CONDITIONING` · `TRACKS` |
| [WanVideo Add Bindweave Embeds](docs-cn/ports-04.md#node-33) | `WanVideoAddBindweaveEmbeds` | 2 / 3 | `WANVIDIMAGE_EMBEDS` · `LATENT` · `MASK` |
| [WanVideo Add Control Embeds](docs-cn/ports-04.md#node-34) | `WanVideoAddControlEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Dual Control Embeds](docs-cn/ports-04.md#node-35) | `WanVideoAddDualControlEmbeds` | 6 / 3 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Extra Latent](docs-cn/ports-04.md#node-36) | `WanVideoAddExtraLatent` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add FlashVSR Input](docs-cn/ports-04.md#node-37) | `WanVideoAddFlashVSRInput` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add LucyEdit Latents](docs-cn/ports-04.md#node-38) | `WanVideoAddLucyEditLatents` | 2 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Lynx Embeds](docs-cn/ports-04.md#node-39) | `WanVideoAddLynxEmbeds` | 6 / 5 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add OneToAll Extend Embeds](docs-cn/ports-04.md#node-40) | `WanVideoAddOneToAllExtendEmbeds` | 6 / 1 | `WANVIDIMAGE_EMBEDS` · `IMAGE` |
| [WanVideo Add OneToAll Pose Embeds](docs-cn/ports-05.md#node-41) | `WanVideoAddOneToAllPoseEmbeds` | 5 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add OneToAll Reference Embeds](docs-cn/ports-05.md#node-42) | `WanVideoAddOneToAllReferenceEmbeds` | 6 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Pusa Noise](docs-cn/ports-05.md#node-43) | `WanVideoAddPusaNoise` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add S2V Embeds](docs-cn/ports-05.md#node-44) | `WanVideoAddS2VEmbeds` | 5 / 5 | `WANVIDIMAGE_EMBEDS` · `INT` |
| [WanVideo Add SCAIL Pose Embeds](docs-cn/ports-05.md#node-45) | `WanVideoAddSCAILPoseEmbeds` | 6 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add SCAIL Reference Embeds](docs-cn/ports-05.md#node-46) | `WanVideoAddSCAILReferenceEmbeds` | 6 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add StandIn Latent](docs-cn/ports-05.md#node-47) | `WanVideoAddStandInLatent` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add SteadyDancer Embeds](docs-cn/ports-05.md#node-48) | `WanVideoAddSteadyDancerEmbeds` | 6 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add StoryMem Latents](docs-cn/ports-05.md#node-49) | `WanVideoAddStoryMemLatents` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add TTMLatents](docs-cn/ports-05.md#node-50) | `WanVideoAddTTMLatents` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add WanMove Tracks](docs-cn/ports-06.md#node-51) | `WanVideoAddWanMoveTracks` | 2 / 3 | `WANVIDIMAGE_EMBEDS` · `TRACKS` |
| [WanVideo Animate Embeds](docs-cn/ports-06.md#node-52) | `WanVideoAnimateEmbeds` | 9 / 8 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Apply NAG](docs-cn/ports-06.md#node-53) | `WanVideoApplyNAG` | 5 / 1 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo ATI Comfy](docs-cn/ports-06.md#node-54) | `WanVideoATI_comfy` | 6 / 0 | `MODEL` |
| [WanVideo ATI Tracks](docs-cn/ports-06.md#node-55) | `WanVideoATITracks` | 8 / 0 | `WANVIDEOMODEL` |
| [WanVideo ATI Tracks Visualize](docs-cn/ports-06.md#node-56) | `WanVideoATITracksVisualize` | 5 / 0 | `IMAGE` |
| [WanVideo Block List](docs-cn/ports-06.md#node-57) | `WanVideoBlockList` | 1 / 0 | `INT` |
| [WanVideo Block Swap](docs-cn/ports-06.md#node-58) | `WanVideoBlockSwap` | 3 / 4 | `BLOCKSWAPARGS` |
| [WanVideo CLIP Text Encoder Loader](docs-cn/ports-06.md#node-59) | `LoadWanVideoClipTextEncoder` | 2 / 1 | `CLIP_VISION` |
| [WanVideo ClipVision Encode](docs-cn/ports-06.md#node-60) | `WanVideoClipVisionEncode` | 7 / 4 | `WANVIDIMAGE_CLIPEMBEDS` |
| [WanVideo Combine Embeds](docs-cn/ports-07.md#node-61) | `WanVideoCombineEmbeds` | 2 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Context Options](docs-cn/ports-07.md#node-62) | `WanVideoContextOptions` | 6 / 2 | `WANVIDCONTEXT` |
| [WanVideo Control Embeds](docs-cn/ports-07.md#node-63) | `WanVideoControlEmbeds` | 3 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Controlnet Apply](docs-cn/ports-07.md#node-64) | `WanVideoControlnet` | 7 / 0 | `WANVIDEOMODEL` |
| [WanVideo Controlnet Loader](docs-cn/ports-07.md#node-65) | `WanVideoControlnetLoader` | 4 / 0 | `WANVIDEOCONTROLNET` |
| [WanVideo Decode](docs-cn/ports-07.md#node-66) | `WanVideoDecode` | 7 / 1 | `IMAGE` |
| [WanVideo Diffusion Forcing Sampler](docs-cn/ports-07.md#node-67) | `WanVideoDiffusionForcingSampler` | 11 / 8 | `LATENT` |
| [WanVideo Draw WanMove Tracks](docs-cn/ports-07.md#node-68) | `WanVideoWanDrawWanMoveTracks` | 2 / 4 | `IMAGE` |
| [WanVideo EasyCache](docs-cn/ports-07.md#node-69) | `WanVideoEasyCache` | 4 / 0 | `CACHEARGS` |
| [WanVideo Empty Embeds](docs-cn/ports-07.md#node-70) | `WanVideoEmptyEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Encode](docs-cn/ports-08.md#node-71) | `WanVideoEncode` | 7 / 3 | `LATENT` |
| [WanVideo Encode Latent Batch](docs-cn/ports-08.md#node-72) | `WanVideoEncodeLatentBatch` | 7 / 0 | `LATENT` |
| [WanVideo Enhance-A-Video](docs-cn/ports-08.md#node-73) | `WanVideoEnhanceAVideo` | 3 / 0 | `FETAARGS` |
| [WanVideo Experimental Args](docs-cn/ports-08.md#node-74) | `WanVideoExperimentalArgs` | 14 / 0 | `EXPERIMENTALARGS` |
| [WanVideo Extra Model Select](docs-cn/ports-08.md#node-75) | `WanVideoExtraModelSelect` | 1 / 1 | `VACEPATH` |
| [WanVideo FlashVSR Decoder Loader](docs-cn/ports-08.md#node-76) | `WanVideoFlashVSRDecoderLoader` | 1 / 1 | `WANVAE` |
| [WanVideo Free Init Args](docs-cn/ports-08.md#node-77) | `WanVideoFreeInitArgs` | 5 / 0 | `FREEINITARGS` |
| [WanVideo FunCamera Embeds](docs-cn/ports-08.md#node-78) | `WanVideoFunCameraEmbeds` | 6 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Image Resize To Closest](docs-cn/ports-08.md#node-79) | `WanVideoImageResizeToClosest` | 4 / 0 | `IMAGE` · `INT` |
| [WanVideo ImageClip Encode (Deprecated)](docs-cn/ports-08.md#node-80) | `WanVideoImageClipEncode` | 6 / 5 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo ImageToVideo Encode](docs-cn/ports-09.md#node-81) | `WanVideoImageToVideoEncode` | 7 / 12 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Latent ReScale](docs-cn/ports-09.md#node-82) | `WanVideoLatentReScale` | 2 / 0 | `LATENT` |
| [WanVideo Long I2V Multi/InfiniteTalk](docs-cn/ports-09.md#node-83) | `WanVideoImageToVideoMultiTalk` | 7 / 5 | `WANVIDIMAGE_EMBEDS` · `STRING` |
| [WanVideo Long SkyReelsV3 A2V](docs-cn/ports-09.md#node-84) | `WanVideoImageToVideoSkyreelsv3_audio` | 9 / 4 | `WANVIDIMAGE_EMBEDS` · `STRING` |
| [WanVideo Loop Args](docs-cn/ports-09.md#node-85) | `WanVideoLoopArgs` | 3 / 0 | `LOOPARGS` |
| [WanVideo Lora Block Edit](docs-cn/ports-09.md#node-86) | `WanVideoLoraBlockEdit` | 40 / 1 | `SELECTEDBLOCKS` |
| [WanVideo Lora Select](docs-cn/ports-09.md#node-87) | `WanVideoLoraSelect` | 2 / 4 | `WANVIDLORA` |
| [WanVideo Lora Select By Name](docs-cn/ports-09.md#node-88) | `WanVideoLoraSelectByName` | 2 / 4 | `WANVIDLORA` |
| [WanVideo Lora Select Multi](docs-cn/ports-09.md#node-89) | `WanVideoLoraSelectMulti` | 10 / 4 | `WANVIDLORA` |
| [WanVideo MagCache](docs-cn/ports-09.md#node-90) | `WanVideoMagCache` | 5 / 0 | `CACHEARGS` |
| [WanVideo MiniMax Remover Embeds](docs-cn/ports-10.md#node-91) | `WanVideoMiniMaxRemoverEmbeds` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Model Loader](docs-cn/ports-10.md#node-92) | `WanVideoModelLoader` | 4 / 10 | `WANVIDEOMODEL` |
| [WanVideo MTV Crafter Motion](docs-cn/ports-10.md#node-93) | `WanVideoAddMTVMotion` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Pass Images From Samples](docs-cn/ports-10.md#node-94) | `WanVideoPassImagesFromSamples` | 1 / 0 | `IMAGE` · `STRING` |
| [WanVideo Phantom Embeds](docs-cn/ports-10.md#node-95) | `WanVideoPhantomEmbeds` | 5 / 4 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Preview Embeds](docs-cn/ports-10.md#node-96) | `WanVideoPreviewEmbeds` | 1 / 0 | `LATENT` · `MASK` |
| [WanVideo RealisDance Latents](docs-cn/ports-10.md#node-97) | `WanVideoRealisDanceLatents` | 3 / 2 | `ADD_COND_LATENTS` |
| [WanVideo ReCamMaster Camera Embed](docs-cn/ports-10.md#node-98) | `WanVideoReCamMasterCameraEmbed` | 2 / 0 | `WANVIDIMAGE_EMBEDS` · `CAMERAPOSES` |
| [WanVideo ReCamMaster Default Camera](docs-cn/ports-10.md#node-99) | `WanVideoReCamMasterDefaultCamera` | 2 / 0 | `CAMERAPOSES` |
| [WanVideo ReCamMaster Generate Orbit Camera](docs-cn/ports-10.md#node-100) | `WanVideoReCamMasterGenerateOrbitCamera` | 2 / 0 | `CAMERAPOSES` |
| [WanVideo RoPE Function](docs-cn/ports-11.md#node-101) | `WanVideoRoPEFunction` | 4 / 0 | `COMBO` |
| [WanVideo Sampler](docs-cn/ports-11.md#node-102) | `WanVideoSampler` | 9 / 21 | `LATENT` |
| [WanVideo Sampler From Settings](docs-cn/ports-11.md#node-103) | `WanVideoSamplerFromSettings` | 1 / 0 | `LATENT` |
| [WanVideo Sampler Settings](docs-cn/ports-11.md#node-104) | `WanVideoSamplerSettings` | 9 / 21 | `SAMPLER_ARGS` |
| [WanVideo Sampler v2](docs-cn/ports-11.md#node-105) | `WanVideoSamplerv2` | 6 / 4 | `LATENT` |
| [WanVideo Scheduler](docs-cn/ports-11.md#node-106) | `WanVideoScheduler` | 5 / 2 | `SIGMAS` · `INT` · `FLOAT` … |
| [WanVideo Scheduler v2](docs-cn/ports-11.md#node-107) | `WanVideoSchedulerv2` | 5 / 2 | `WANVIDEOSCHEDULER` |
| [WanVideo Set Attention Mode Override](docs-cn/ports-11.md#node-108) | `WanVideoSetAttentionModeOverride` | 5 / 1 | `WANVIDEOMODEL` |
| [WanVideo Set BlockSwap](docs-cn/ports-11.md#node-109) | `WanVideoSetBlockSwap` | 1 / 1 | `WANVIDEOMODEL` |
| [WanVideo Set LoRAs](docs-cn/ports-11.md#node-110) | `WanVideoSetLoRAs` | 1 / 1 | `WANVIDEOMODEL` |
| [WanVideo Set Radial Attention](docs-cn/ports-12.md#node-111) | `WanVideoSetRadialAttention` | 7 / 0 | `WANVIDEOMODEL` |
| [WanVideo Sigma To Step](docs-cn/ports-12.md#node-112) | `WanVideoSigmaToStep` | 1 / 0 | `INT` |
| [WanVideo SLG](docs-cn/ports-12.md#node-113) | `WanVideoSLG` | 3 / 0 | `SLGARGS` |
| [WanVideo SVIPro Embeds](docs-cn/ports-12.md#node-114) | `WanVideoSVIProEmbeds` | 2 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo T5 Text Encoder Loader](docs-cn/ports-12.md#node-115) | `LoadWanVideoT5TextEncoder` | 2 / 2 | `WANTEXTENCODER` |
| [WanVideo TeaCache](docs-cn/ports-12.md#node-116) | `WanVideoTeaCache` | 5 / 1 | `CACHEARGS` |
| [WanVideo TextEmbed Bridge](docs-cn/ports-12.md#node-117) | `WanVideoTextEmbedBridge` | 1 / 1 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo TextEncode](docs-cn/ports-12.md#node-118) | `WanVideoTextEncode` | 2 / 5 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo TextEncode Cached](docs-cn/ports-12.md#node-119) | `WanVideoTextEncodeCached` | 7 / 1 | `WANVIDEOTEXTEMBEDS` · `STRING` |
| [WanVideo TextEncodeSingle](docs-cn/ports-12.md#node-120) | `WanVideoTextEncodeSingle` | 1 / 5 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo Tiny VAE Loader](docs-cn/ports-13.md#node-121) | `WanVideoTinyVAELoader` | 1 / 2 | `WANVAE` |
| [WanVideo Torch Compile Settings](docs-cn/ports-13.md#node-122) | `WanVideoTorchCompileSettings` | 6 / 3 | `WANCOMPILEARGS` |
| [WanVideo UltraVico Settings](docs-cn/ports-13.md#node-123) | `WanVideoUltraVicoSettings` | 2 / 0 | `WANVIDEOMODEL` |
| [WanVideo Uni3C Controlnet Loader](docs-cn/ports-13.md#node-124) | `WanVideoUni3C_ControlnetLoader` | 5 / 1 | `WANVIDEOCONTROLNET` |
| [WanVideo Uni3C Embeds](docs-cn/ports-13.md#node-125) | `WanVideoUni3C_embeds` | 4 / 3 | `UNI3C_EMBEDS` |
| [WanVideo UniAnimate DWPose Detector](docs-cn/ports-13.md#node-126) | `WanVideoUniAnimateDWPoseDetector` | 11 / 1 | `IMAGE` |
| [WanVideo UniAnimate Pose Input](docs-cn/ports-13.md#node-127) | `WanVideoUniAnimatePoseInput` | 4 / 1 | `UNIANIMATE_POSE` |
| [WanVideo UniLumos Embeds](docs-cn/ports-13.md#node-128) | `WanVideoUniLumosEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo VACE Encode](docs-cn/ports-13.md#node-129) | `WanVideoVACEEncode` | 7 / 5 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo VACE Module Select](docs-cn/ports-13.md#node-130) | `WanVideoVACEModelSelect` | 1 / 0 | `VACEPATH` |
| [WanVideo VACE Start To End Frame](docs-cn/ports-14.md#node-131) | `WanVideoVACEStartToEndFrame` | 2 / 6 | `IMAGE` · `MASK` |
| [WanVideo VAE Loader](docs-cn/ports-14.md#node-132) | `WanVideoVAELoader` | 1 / 4 | `WANVAE` |
| [WanVideo VRAM Management](docs-cn/ports-14.md#node-133) | `WanVideoVRAMManagement` | 1 / 0 | `VRAM_MANAGEMENTARGS` |
| [WanVideoLongCatAvatarExtendEmbeds](docs-cn/ports-14.md#node-134) | `WanVideoLongCatAvatarExtendEmbeds` | 8 / 4 | `WANVIDIMAGE_EMBEDS` · `LATENT` |
| [WanVideoSampler v2 Extra Args](docs-cn/ports-14.md#node-135) | `WanVideoSamplerExtraArgs` | 0 / 12 | `WANVIDSAMPLEREXTRAARGS` |
| [Wav2vec2 Model Loader](docs-cn/ports-14.md#node-136) | `Wav2VecModelLoader` | 3 / 0 | `WAV2VECMODEL` |
| [Whisper Model Loader](docs-cn/ports-14.md#node-137) | `WhisperModelLoader` | 3 / 0 | `WHISPERMODEL` |
| [Ovi MMAudio VAE Loader](docs-cn/ports-14.md#node-138) | `OviMMAudioVAELoader` | 3 / 0 | `MMAUDIOVAE` |
| [WanVideo Add MMAudio To Latents](docs-cn/ports-14.md#node-139) | `WanVideoAddOviAudioToLatents` | 2 / 0 | `LATENT` |
| [WanVideo Decode Ovi Audio](docs-cn/ports-14.md#node-140) | `WanVideoDecodeOviAudio` | 2 / 0 | `AUDIO` |
| [WanVideo Empty MMAudio Latents](docs-cn/ports-15.md#node-141) | `WanVideoEmptyMMAudioLatents` | 1 / 0 | `LATENT` |
| [WanVideo Encode Ovi Audio](docs-cn/ports-15.md#node-142) | `WanVideoEncodeOviAudio` | 2 / 0 | `LATENT` |
| [WanVideo Ovi CFG](docs-cn/ports-15.md#node-143) | `WanVideoOviCFG` | 2 / 1 | `WANVIDEOTEXTEMBEDS` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-wanvideowrapper-offline

Offline-ready, memory-guarded repackaging of [ComfyUI-WanVideoWrapper](https://github.com/kijai/ComfyUI-WanVideoWrapper) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`262` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `11` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `1` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: color_matcher.


</details>
