# WanVideoWrapper · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [ControlNet Preprocessors/Pose Keypoint Postprocess](#group-1) (1)
- [KJNodes/masking](#group-2) (1)
- [WanVideoWrapper](#group-3) (135)
- [WanVideoWrapper/Ovi](#group-4) (6)

</details>

<a name="group-1"></a>

### ControlNet Preprocessors/Pose Keypoint Postprocess

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Face Mask From Pose Keypoints](ports-01.md#node-1) | `FaceMaskFromPoseKeypoints` | 2 / 0 | `MASK` |

<a name="group-2"></a>

### KJNodes/masking

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Draw Gaussian Noise On Image](ports-01.md#node-2) | `DrawGaussianNoiseOnImage` | 2 / 2 | `IMAGE` |

<a name="group-3"></a>

### WanVideoWrapper

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [(Down)load Wav2Vec Model](ports-01.md#node-3) | `DownloadAndLoadWav2VecModel` | 3 / 0 | `WAV2VECMODEL` |
| [(Download)Load NLF Model](ports-01.md#node-4) | `DownloadAndLoadNLFModel` | 1 / 1 | `NLFMODEL` |
| [Create CFG Schedule Float List](ports-01.md#node-5) | `CreateCFGScheduleFloatList` | 6 / 0 | `FLOAT` |
| [Create Schedule Float List](ports-01.md#node-6) | `CreateScheduleFloatList` | 7 / 0 | `FLOAT` |
| [Draw ArcFace Landmarks](ports-01.md#node-7) | `DrawArcFaceLandmarks` | 2 / 1 | `IMAGE` |
| [Draw NLF Poses](ports-01.md#node-8) | `DrawNLFPoses` | 3 / 3 | `IMAGE` |
| [Dummy Comfy Wan Model Object](ports-01.md#node-9) | `DummyComfyWanModelObject` | 1 / 0 | `MODEL` |
| [Extract Start Frames For Continuations](ports-01.md#node-10) | `ExtractStartFramesForContinuations` | 2 / 0 | `IMAGE` |
| [FantasyTalking Model Loader](ports-02.md#node-11) | `FantasyTalkingModelLoader` | 2 / 0 | `FANTASYTALKINGMODEL` |
| [FantasyTalking Wav2Vec Embeds](ports-02.md#node-12) | `FantasyTalkingWav2VecEmbeds` | 7 / 0 | `FANTASYTALKING_EMBEDS` |
| [HuMo Embeds](ports-02.md#node-13) | `HuMoEmbeds` | 7 / 5 | `WANVIDIMAGE_EMBEDS` |
| [Load Lynx Resampler](ports-02.md#node-14) | `LoadLynxResampler` | 2 / 0 | `LYNXRESAMPLER` |
| [Load NLF Model](ports-02.md#node-15) | `LoadNLFModel` | 1 / 1 | `NLFMODEL` |
| [Load VQVAE](ports-02.md#node-16) | `LoadVQVAE` | 1 / 0 | `VQVAE` |
| [LongCat Avatar Whisper Embeds (v1.5)](ports-02.md#node-17) | `LongCatAvatarWhisperEmbeds` | 8 / 4 | `MULTITALK_EMBEDS` · `AUDIO` · `INT` |
| [Lynx Encode Face IP](ports-02.md#node-18) | `LynxEncodeFaceIP` | 2 / 0 | `LYNXIP` |
| [Lynx InsightFace Crop](ports-02.md#node-19) | `LynxInsightFaceCrop` | 1 / 0 | `IMAGE` |
| [Mocha Embeds](ports-02.md#node-20) | `MochaEmbeds` | 5 / 2 | `WANVIDIMAGE_EMBEDS` |
| [MTV Crafter Encode Poses](ports-03.md#node-21) | `MTVCrafterEncodePoses` | 2 / 0 | `MTVCRAFTERMOTION` · `NLFPRED` |
| [Multi/InfiniteTalk Model Loader](ports-03.md#node-22) | `MultiTalkModelLoader` | 1 / 0 | `MULTITALKMODEL` |
| [Multi/InfiniteTalk Wav2vec2 Embeds](ports-03.md#node-23) | `MultiTalkWav2VecEmbeds` | 8 / 6 | `MULTITALK_EMBEDS` · `AUDIO` · `INT` |
| [MultiTalk Silent Embeds](ports-03.md#node-24) | `MultiTalkSilentEmbeds` | 1 / 0 | `MULTITALK_EMBEDS` |
| [NLF Predict](ports-03.md#node-25) | `NLFPredict` | 2 / 1 | `NLFPRED` · `BBOX` |
| [Normalize Audio Loudness](ports-03.md#node-26) | `NormalizeAudioLoudness` | 2 / 0 | `AUDIO` |
| [Qwen Loader](ports-03.md#node-27) | `QwenLoader` | 3 / 0 | `QWENMODEL` |
| [ReCamMaster Pose Visualizer](ports-03.md#node-28) | `ReCamMasterPoseVisualizer` | 5 / 0 | `IMAGE` |
| [TextImageEncodeQwenVL](ports-03.md#node-29) | `TextImageEncodeQwenVL` | 2 / 1 | `QWENVL_EMBEDS` |
| [Wan Video Prompt Extender](ports-03.md#node-30) | `WanVideoPromptExtender` | 5 / 3 | `STRING` |
| [Wan Video Prompt Extender Select](ports-04.md#node-31) | `WanVideoPromptExtenderSelect` | 3 / 2 | `WANVIDEOPROMPTEXTENDER_ARGS` |
| [WanMove Native](ports-04.md#node-32) | `WanMove_native` | 2 / 1 | `CONDITIONING` · `TRACKS` |
| [WanVideo Add Bindweave Embeds](ports-04.md#node-33) | `WanVideoAddBindweaveEmbeds` | 2 / 3 | `WANVIDIMAGE_EMBEDS` · `LATENT` · `MASK` |
| [WanVideo Add Control Embeds](ports-04.md#node-34) | `WanVideoAddControlEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Dual Control Embeds](ports-04.md#node-35) | `WanVideoAddDualControlEmbeds` | 6 / 3 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Extra Latent](ports-04.md#node-36) | `WanVideoAddExtraLatent` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add FlashVSR Input](ports-04.md#node-37) | `WanVideoAddFlashVSRInput` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add LucyEdit Latents](ports-04.md#node-38) | `WanVideoAddLucyEditLatents` | 2 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Lynx Embeds](ports-04.md#node-39) | `WanVideoAddLynxEmbeds` | 6 / 5 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add OneToAll Extend Embeds](ports-04.md#node-40) | `WanVideoAddOneToAllExtendEmbeds` | 6 / 1 | `WANVIDIMAGE_EMBEDS` · `IMAGE` |
| [WanVideo Add OneToAll Pose Embeds](ports-05.md#node-41) | `WanVideoAddOneToAllPoseEmbeds` | 5 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add OneToAll Reference Embeds](ports-05.md#node-42) | `WanVideoAddOneToAllReferenceEmbeds` | 6 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Pusa Noise](ports-05.md#node-43) | `WanVideoAddPusaNoise` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add S2V Embeds](ports-05.md#node-44) | `WanVideoAddS2VEmbeds` | 5 / 5 | `WANVIDIMAGE_EMBEDS` · `INT` |
| [WanVideo Add SCAIL Pose Embeds](ports-05.md#node-45) | `WanVideoAddSCAILPoseEmbeds` | 6 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add SCAIL Reference Embeds](ports-05.md#node-46) | `WanVideoAddSCAILReferenceEmbeds` | 6 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add StandIn Latent](ports-05.md#node-47) | `WanVideoAddStandInLatent` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add SteadyDancer Embeds](ports-05.md#node-48) | `WanVideoAddSteadyDancerEmbeds` | 6 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add StoryMem Latents](ports-05.md#node-49) | `WanVideoAddStoryMemLatents` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add TTMLatents](ports-05.md#node-50) | `WanVideoAddTTMLatents` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add WanMove Tracks](ports-06.md#node-51) | `WanVideoAddWanMoveTracks` | 2 / 3 | `WANVIDIMAGE_EMBEDS` · `TRACKS` |
| [WanVideo Animate Embeds](ports-06.md#node-52) | `WanVideoAnimateEmbeds` | 9 / 8 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Apply NAG](ports-06.md#node-53) | `WanVideoApplyNAG` | 5 / 1 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo ATI Comfy](ports-06.md#node-54) | `WanVideoATI_comfy` | 6 / 0 | `MODEL` |
| [WanVideo ATI Tracks](ports-06.md#node-55) | `WanVideoATITracks` | 8 / 0 | `WANVIDEOMODEL` |
| [WanVideo ATI Tracks Visualize](ports-06.md#node-56) | `WanVideoATITracksVisualize` | 5 / 0 | `IMAGE` |
| [WanVideo Block List](ports-06.md#node-57) | `WanVideoBlockList` | 1 / 0 | `INT` |
| [WanVideo Block Swap](ports-06.md#node-58) | `WanVideoBlockSwap` | 3 / 4 | `BLOCKSWAPARGS` |
| [WanVideo CLIP Text Encoder Loader](ports-06.md#node-59) | `LoadWanVideoClipTextEncoder` | 2 / 1 | `CLIP_VISION` |
| [WanVideo ClipVision Encode](ports-06.md#node-60) | `WanVideoClipVisionEncode` | 7 / 4 | `WANVIDIMAGE_CLIPEMBEDS` |
| [WanVideo Combine Embeds](ports-07.md#node-61) | `WanVideoCombineEmbeds` | 2 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Context Options](ports-07.md#node-62) | `WanVideoContextOptions` | 6 / 2 | `WANVIDCONTEXT` |
| [WanVideo Control Embeds](ports-07.md#node-63) | `WanVideoControlEmbeds` | 3 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Controlnet Apply](ports-07.md#node-64) | `WanVideoControlnet` | 7 / 0 | `WANVIDEOMODEL` |
| [WanVideo Controlnet Loader](ports-07.md#node-65) | `WanVideoControlnetLoader` | 4 / 0 | `WANVIDEOCONTROLNET` |
| [WanVideo Decode](ports-07.md#node-66) | `WanVideoDecode` | 7 / 1 | `IMAGE` |
| [WanVideo Diffusion Forcing Sampler](ports-07.md#node-67) | `WanVideoDiffusionForcingSampler` | 11 / 8 | `LATENT` |
| [WanVideo Draw WanMove Tracks](ports-07.md#node-68) | `WanVideoWanDrawWanMoveTracks` | 2 / 4 | `IMAGE` |
| [WanVideo EasyCache](ports-07.md#node-69) | `WanVideoEasyCache` | 4 / 0 | `CACHEARGS` |
| [WanVideo Empty Embeds](ports-07.md#node-70) | `WanVideoEmptyEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Encode](ports-08.md#node-71) | `WanVideoEncode` | 7 / 3 | `LATENT` |
| [WanVideo Encode Latent Batch](ports-08.md#node-72) | `WanVideoEncodeLatentBatch` | 7 / 0 | `LATENT` |
| [WanVideo Enhance-A-Video](ports-08.md#node-73) | `WanVideoEnhanceAVideo` | 3 / 0 | `FETAARGS` |
| [WanVideo Experimental Args](ports-08.md#node-74) | `WanVideoExperimentalArgs` | 14 / 0 | `EXPERIMENTALARGS` |
| [WanVideo Extra Model Select](ports-08.md#node-75) | `WanVideoExtraModelSelect` | 1 / 1 | `VACEPATH` |
| [WanVideo FlashVSR Decoder Loader](ports-08.md#node-76) | `WanVideoFlashVSRDecoderLoader` | 1 / 1 | `WANVAE` |
| [WanVideo Free Init Args](ports-08.md#node-77) | `WanVideoFreeInitArgs` | 5 / 0 | `FREEINITARGS` |
| [WanVideo FunCamera Embeds](ports-08.md#node-78) | `WanVideoFunCameraEmbeds` | 6 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Image Resize To Closest](ports-08.md#node-79) | `WanVideoImageResizeToClosest` | 4 / 0 | `IMAGE` · `INT` |
| [WanVideo ImageClip Encode (Deprecated)](ports-08.md#node-80) | `WanVideoImageClipEncode` | 6 / 5 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo ImageToVideo Encode](ports-09.md#node-81) | `WanVideoImageToVideoEncode` | 7 / 12 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Latent ReScale](ports-09.md#node-82) | `WanVideoLatentReScale` | 2 / 0 | `LATENT` |
| [WanVideo Long I2V Multi/InfiniteTalk](ports-09.md#node-83) | `WanVideoImageToVideoMultiTalk` | 7 / 5 | `WANVIDIMAGE_EMBEDS` · `STRING` |
| [WanVideo Long SkyReelsV3 A2V](ports-09.md#node-84) | `WanVideoImageToVideoSkyreelsv3_audio` | 9 / 4 | `WANVIDIMAGE_EMBEDS` · `STRING` |
| [WanVideo Loop Args](ports-09.md#node-85) | `WanVideoLoopArgs` | 3 / 0 | `LOOPARGS` |
| [WanVideo Lora Block Edit](ports-09.md#node-86) | `WanVideoLoraBlockEdit` | 40 / 1 | `SELECTEDBLOCKS` |
| [WanVideo Lora Select](ports-09.md#node-87) | `WanVideoLoraSelect` | 2 / 4 | `WANVIDLORA` |
| [WanVideo Lora Select By Name](ports-09.md#node-88) | `WanVideoLoraSelectByName` | 2 / 4 | `WANVIDLORA` |
| [WanVideo Lora Select Multi](ports-09.md#node-89) | `WanVideoLoraSelectMulti` | 10 / 4 | `WANVIDLORA` |
| [WanVideo MagCache](ports-09.md#node-90) | `WanVideoMagCache` | 5 / 0 | `CACHEARGS` |
| [WanVideo MiniMax Remover Embeds](ports-10.md#node-91) | `WanVideoMiniMaxRemoverEmbeds` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Model Loader](ports-10.md#node-92) | `WanVideoModelLoader` | 4 / 10 | `WANVIDEOMODEL` |
| [WanVideo MTV Crafter Motion](ports-10.md#node-93) | `WanVideoAddMTVMotion` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Pass Images From Samples](ports-10.md#node-94) | `WanVideoPassImagesFromSamples` | 1 / 0 | `IMAGE` · `STRING` |
| [WanVideo Phantom Embeds](ports-10.md#node-95) | `WanVideoPhantomEmbeds` | 5 / 4 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Preview Embeds](ports-10.md#node-96) | `WanVideoPreviewEmbeds` | 1 / 0 | `LATENT` · `MASK` |
| [WanVideo RealisDance Latents](ports-10.md#node-97) | `WanVideoRealisDanceLatents` | 3 / 2 | `ADD_COND_LATENTS` |
| [WanVideo ReCamMaster Camera Embed](ports-10.md#node-98) | `WanVideoReCamMasterCameraEmbed` | 2 / 0 | `WANVIDIMAGE_EMBEDS` · `CAMERAPOSES` |
| [WanVideo ReCamMaster Default Camera](ports-10.md#node-99) | `WanVideoReCamMasterDefaultCamera` | 2 / 0 | `CAMERAPOSES` |
| [WanVideo ReCamMaster Generate Orbit Camera](ports-10.md#node-100) | `WanVideoReCamMasterGenerateOrbitCamera` | 2 / 0 | `CAMERAPOSES` |
| [WanVideo RoPE Function](ports-11.md#node-101) | `WanVideoRoPEFunction` | 4 / 0 | `COMBO` |
| [WanVideo Sampler](ports-11.md#node-102) | `WanVideoSampler` | 9 / 21 | `LATENT` |
| [WanVideo Sampler From Settings](ports-11.md#node-103) | `WanVideoSamplerFromSettings` | 1 / 0 | `LATENT` |
| [WanVideo Sampler Settings](ports-11.md#node-104) | `WanVideoSamplerSettings` | 9 / 21 | `SAMPLER_ARGS` |
| [WanVideo Sampler v2](ports-11.md#node-105) | `WanVideoSamplerv2` | 6 / 4 | `LATENT` |
| [WanVideo Scheduler](ports-11.md#node-106) | `WanVideoScheduler` | 5 / 2 | `SIGMAS` · `INT` · `FLOAT` … |
| [WanVideo Scheduler v2](ports-11.md#node-107) | `WanVideoSchedulerv2` | 5 / 2 | `WANVIDEOSCHEDULER` |
| [WanVideo Set Attention Mode Override](ports-11.md#node-108) | `WanVideoSetAttentionModeOverride` | 5 / 1 | `WANVIDEOMODEL` |
| [WanVideo Set BlockSwap](ports-11.md#node-109) | `WanVideoSetBlockSwap` | 1 / 1 | `WANVIDEOMODEL` |
| [WanVideo Set LoRAs](ports-11.md#node-110) | `WanVideoSetLoRAs` | 1 / 1 | `WANVIDEOMODEL` |
| [WanVideo Set Radial Attention](ports-12.md#node-111) | `WanVideoSetRadialAttention` | 7 / 0 | `WANVIDEOMODEL` |
| [WanVideo Sigma To Step](ports-12.md#node-112) | `WanVideoSigmaToStep` | 1 / 0 | `INT` |
| [WanVideo SLG](ports-12.md#node-113) | `WanVideoSLG` | 3 / 0 | `SLGARGS` |
| [WanVideo SVIPro Embeds](ports-12.md#node-114) | `WanVideoSVIProEmbeds` | 2 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo T5 Text Encoder Loader](ports-12.md#node-115) | `LoadWanVideoT5TextEncoder` | 2 / 2 | `WANTEXTENCODER` |
| [WanVideo TeaCache](ports-12.md#node-116) | `WanVideoTeaCache` | 5 / 1 | `CACHEARGS` |
| [WanVideo TextEmbed Bridge](ports-12.md#node-117) | `WanVideoTextEmbedBridge` | 1 / 1 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo TextEncode](ports-12.md#node-118) | `WanVideoTextEncode` | 2 / 5 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo TextEncode Cached](ports-12.md#node-119) | `WanVideoTextEncodeCached` | 7 / 1 | `WANVIDEOTEXTEMBEDS` · `STRING` |
| [WanVideo TextEncodeSingle](ports-12.md#node-120) | `WanVideoTextEncodeSingle` | 1 / 5 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo Tiny VAE Loader](ports-13.md#node-121) | `WanVideoTinyVAELoader` | 1 / 2 | `WANVAE` |
| [WanVideo Torch Compile Settings](ports-13.md#node-122) | `WanVideoTorchCompileSettings` | 6 / 3 | `WANCOMPILEARGS` |
| [WanVideo UltraVico Settings](ports-13.md#node-123) | `WanVideoUltraVicoSettings` | 2 / 0 | `WANVIDEOMODEL` |
| [WanVideo Uni3C Controlnet Loader](ports-13.md#node-124) | `WanVideoUni3C_ControlnetLoader` | 5 / 1 | `WANVIDEOCONTROLNET` |
| [WanVideo Uni3C Embeds](ports-13.md#node-125) | `WanVideoUni3C_embeds` | 4 / 3 | `UNI3C_EMBEDS` |
| [WanVideo UniAnimate DWPose Detector](ports-13.md#node-126) | `WanVideoUniAnimateDWPoseDetector` | 11 / 1 | `IMAGE` |
| [WanVideo UniAnimate Pose Input](ports-13.md#node-127) | `WanVideoUniAnimatePoseInput` | 4 / 1 | `UNIANIMATE_POSE` |
| [WanVideo UniLumos Embeds](ports-13.md#node-128) | `WanVideoUniLumosEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo VACE Encode](ports-13.md#node-129) | `WanVideoVACEEncode` | 7 / 5 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo VACE Module Select](ports-13.md#node-130) | `WanVideoVACEModelSelect` | 1 / 0 | `VACEPATH` |
| [WanVideo VACE Start To End Frame](ports-14.md#node-131) | `WanVideoVACEStartToEndFrame` | 2 / 6 | `IMAGE` · `MASK` |
| [WanVideo VAE Loader](ports-14.md#node-132) | `WanVideoVAELoader` | 1 / 4 | `WANVAE` |
| [WanVideo VRAM Management](ports-14.md#node-133) | `WanVideoVRAMManagement` | 1 / 0 | `VRAM_MANAGEMENTARGS` |
| [WanVideoLongCatAvatarExtendEmbeds](ports-14.md#node-134) | `WanVideoLongCatAvatarExtendEmbeds` | 8 / 4 | `WANVIDIMAGE_EMBEDS` · `LATENT` |
| [WanVideoSampler v2 Extra Args](ports-14.md#node-135) | `WanVideoSamplerExtraArgs` | 0 / 12 | `WANVIDSAMPLEREXTRAARGS` |
| [Wav2vec2 Model Loader](ports-14.md#node-136) | `Wav2VecModelLoader` | 3 / 0 | `WAV2VECMODEL` |
| [Whisper Model Loader](ports-14.md#node-137) | `WhisperModelLoader` | 3 / 0 | `WHISPERMODEL` |

<a name="group-4"></a>

### WanVideoWrapper/Ovi

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Ovi MMAudio VAE Loader](ports-14.md#node-138) | `OviMMAudioVAELoader` | 3 / 0 | `MMAUDIOVAE` |
| [WanVideo Add MMAudio To Latents](ports-14.md#node-139) | `WanVideoAddOviAudioToLatents` | 2 / 0 | `LATENT` |
| [WanVideo Decode Ovi Audio](ports-14.md#node-140) | `WanVideoDecodeOviAudio` | 2 / 0 | `AUDIO` |
| [WanVideo Empty MMAudio Latents](ports-15.md#node-141) | `WanVideoEmptyMMAudioLatents` | 1 / 0 | `LATENT` |
| [WanVideo Encode Ovi Audio](ports-15.md#node-142) | `WanVideoEncodeOviAudio` | 2 / 0 | `LATENT` |
| [WanVideo Ovi CFG](ports-15.md#node-143) | `WanVideoOviCFG` | 2 / 1 | `WANVIDEOTEXTEMBEDS` |
