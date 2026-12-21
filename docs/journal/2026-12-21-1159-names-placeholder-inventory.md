# 2026-12-21: every placeholder name in src/ named (names)

The user asked for an inventory of the functions and variables still carrying placeholder names, and for none to be
left. The build matches after every step (`tools/build.py` ends in `matches`).

## Done

**The scan.** Live code in `src/` only (comments and strings stripped), for IDA, offset and address names (`field_N`,
`m_fieldN`, `nullsub_N`, `sub_N`, `unk_N`, `UNK_MACRO_N`, `FuncN`, `<x>Unused<address>`, `bUnknownN`, `m_UnknownN`,
`IsFieldNSet`, a `_padN` read or written as a member) and for generic names with no `real name unknown` marker
(`bSomething`, `CUserTracksStuff`, `InitUnknownRenderingSubsystem`). Every candidate was checked against libGTASA's
DWARF names and symbols, the RenderWare 3.6 SDK headers and the WMF, DirectX, EAX and QuickTime SDK headers: a name
found in any of them is the original's and isn't one. About 190 were left, in seven groups.

**The renames.** Real names where a source has them; otherwise named from the code's use, with
`real name unknown: ... (was <old>)`. tools/report/functions.csv keeps the old names (it's frozen).

| Group | Old | New | Source |
|---|---|---|---|
| CMenuManager | m_field2c, m_field70/m_field74, m_field15f | waypoint_blip, MAP_AREA_X/MAP_AREA_Y, SelectedSlot | libGTASA's DWARF |
| | m_field0, m_field4, m_field24, m_field30, m_field32, m_field33, m_field35, m_field3c, m_field45, m_field5a, m_field5b, m_field5c, m_field5e, m_field5f, m_fieldec, m_fieldf4, m_field1ade, m_field1ae8, IsField5cSet | m_bStatScrollUp, m_fStatScrollSpeed, m_PrefsRadarMode, m_nLegendMenu, m_bWantsToCloseMenu, m_bWantsToOpenMenu, m_bOpenMenuSilently, m_PrefsBrightness, m_bShowLegendGroup, m_bHoldMapStreaming, m_bLoadingMap, m_bMenuActive, m_bRestartToMenu, m_bActivateSaveMenu, m_pEditTarget, m_bSaveMenuFromScript, m_bApplyVideoSettings, m_bActionIsCombo, IsMenuActive | invented |
| | sMenuEntry's m_Unknown10[2], m_Unknown11 | m_nAlign; the two bytes nothing read, 0 in every entry, are the compiler's alignment now (layout and the table's bytes unchanged) | invented |
| Windows layer | psGlobalType m_field14 | lastRenderTime | libGTASA's DWARF |
| | psGlobalType m_field0, m_field4, m_field18, m_field1c, m_field20, m_field24 | hWnd, hInstance, pDirectInput, pMouseDevice, pJoy1Device, pJoy2Device | invented |
| | CGamma m_field0, m_field4, m_field8, m_fieldc | m_bCanSetGamma, m_fInitialGamma, m_fCurrentGamma, m_fRequestedGamma | invented |
| | CPad field_111, field_116; nullsub_330 | HornHistory, HornHistoryIndex; CPad::ProcessPCSpecificStuff | invented; libGTASA's Pad.o |
| | CdStreamReadInfo field_1c | overlapped | invented |
| | nUnusedB70178, nUnusedB717D0 | ControllerConfigUnusedBss, DebugUnusedBss | invented, as MainUnusedBss |
| | jpeglib.h stub's pads | libjpeg 6b's own members (thirdparty/jpeg-6b) | libjpeg 6b |
| Replay | CAddressInReplayBuffer field_0/4/8 | m_nOffset, m_pBuffer, m_nBufferIndex | invented |
| | CPacketVehicleUpdate field_0 ... field_30 | m_nType, m_nIndex, m_nHealth, m_nGasPedal, m_Matrix, m_aDoorAngles, m_nModelIndex, m_nPanels, m_aMoveSpeed, m_nSteerAngle, m_aWheelRatios, m_aWheelPitchAngles, m_nMissingDoors, m_nColour1, m_nColour2, bRenderScorched, bIsVisible, bTunnel, bTunnelTransition, m_nVehicleType | invented |
| | CPacketNewPed, CPacketPlayerClothes field_N | m_nType, m_nIndex, m_nModelIndex, m_nPedType; m_aModelKeys, m_aTextureKeys, m_nFatStat, m_nStrengthStat | invented |
| | aUnusedA4308C, aUnused97FB10, nUnused97FAFC, nUnused97FAF0, nUnused97F67C, bUnused97F66C, nUnused97F668, nUnusedInit1-5 | aReplayUnusedByMode, aReplayUnusedByPlaybackCam, nReplayUnusedByStoredCam, nReplayUnusedByStoredClock, nReplayUnusedByPoolConversion, bReplayUnusedByLookAroundCam, nReplayUnusedBssStart, nReplayClearedByInit1-5 | invented |
| | CPedFlags bUnknown117, CVehicleFlags bUnknown59 | bCreatedForReplay (both) | invented: PC-only bits past Android's last |
| Audio | CAEAudioHardware field_DA0, DA4, DAC, E0C | m_pDirectSound, m_dwSpeakerConfig, m_dsCaps, m_pDirectSound3DListener | invented |
| | CAEBankLoader field_18 ... field_66c | m_nBankBufferSize, m_pBankBuffer, m_pPakFileHandles, m_aRequests, m_nOldestRequest, m_nNumRequests, m_nNextRequest, m_nStreamChannel, m_aBankSlotSounds | invented |
| | CAEStreamThread field_4, CAESmoothFadeThread unk_4 | m_threadID, m_ThreadID | invented |
| | CUserTracksStuff, userTracksStuff, Func4f2fb0 | CAEUserRadioTrackManager, AEUserRadioTrackManager, Shutdown | invented, after the unit |
| | bSomething | bApplyEnvironment | invented |
| | CAEAudioHardware m_nDA8; _padDA9[3] | m_nEAXState; removed (the compiler's alignment before m_dsCaps's DWORDs puts the same 3 bytes there) | invented, after GetEAXState |
| | AudioFileQT.cpp's pads | CmpSoundHeader's members | QuickTime 6 SDK |
| Camera | CCam field_6c, _pad78, field_7c | m_fDimensionOfHighestNearCar, m_fMinDistAwayFromCamWhenInterPolating, m_fPedBetweenCameraHeightOffset | libGTASA's DWARF |
| | CCam field_2c, field_30, field_34, field_48, field_4c, field_50, field_8c | m_fUnusedAngle, m_fUnusedZeroed1-6 | invented: Init only sets them |
| | CCamera _pad1f[0], _pad1f[1] | m_bInFirstPersonOnFoot, m_bLeftFirstPersonByTargeting | invented |
| | nullsub_292-301, 303-305, 307; nullsub_302 | CCam::EmptyCamFunction1-14; EmptyCameraFunction | invented |
| | UNK_MACRO_51B850, UNK_MACRO_51A740, UNK_MACRO_51CC30 | CAM_SMOOTH_LERP, CAM_LERP, CAM_ONE_TO_MINUS_ONE | invented |
| The rest | nullsub_224, 409, 367, 388, 344, 345, 415, 428, 449, 470, 471, 478, 479 | EmptyPlayerPedFunction2/3, CPed::EmptyPedFunction, EmptyPedFightFunction, EmptyHudFunction1/2, EmptySkeletonFunction, EmptyHeliFunction, EmptyStencilShadowsFunction, EmptyMemoryMgrFunction1/2, EmptyWeaponFunction, EmptyWeaponEffectsFunction | invented: libGTASA has no empty function between the same neighbours |
| | unk_c09898, bUnusedC0BC14 | PedFightUnusedBss, PlayerPedUnusedBss | invented, as MainUnusedBss |
| | UNK_MACRO_6354D0, UNK_MACRO_66E710, UNK_MACRO_6DE880 | HAS_PROGRESS_FOR_TASK, COSINE_EASE_DOWN, RANDOM_IN_RANGE | invented |
| | InitUnknownRenderingSubsystem | InitStencilShadows | invented: ShutdownStencilShadows' counterpart |
| | ClothesBuilder.cpp's locals txd18, txd10, txd14 (frame offsets; the DWARF's three are legsTxdIndex, faceTxdIndex, feetTxdIndex) | torsoTxdIndex, chainTxdIndexA, chainTxdIndexB | invented |
| RenderWare | RpWorldClumpExt unk4, rpWorldObjGlobals unk8, sub_80ba30_inline | renderFrame, frustumRenderFrame, StatsSub | invented |

## Decided

- **Not placeholders, left as they are.** Names in libGTASA's DWARF or an SDK (Temp1-8, xxx, pad1-4, Dummy1, stuff,
  unused, pUnkCert, the `...Stuff` functions and flags, `__pad0`), QuickTime's `siUnknownInfoType`, RW's `unused1`/`unused3`
  parameters, enum values (`RACE_UNKNOWN`, `AE_*_UNUSED*`), and the names already given under the naming rule with their
  marker (the `Empty*Function` stubs, `fUnusedCam*`, `gRealTimeShadowUnused*`, `MainUnused*`).
- **Pads that stay.** Every `_padN` left in `src/` is declaration only, nothing reads or writes one: alignment, or bytes no
  code touches and Android has no member for (Frontend.h `_pad28`, AEAudioChannel.h `_pad10`, Camera.h `_pad20`/`_pad3c`,
  the replay packets' tails). d3d9raster.h's `pad02` is rasterFormat's always-zero low byte, now commented. A pad the
  compiler's own alignment would put in the same place goes instead (`_padDA9`).
- **The first scan missed a shape.** A type prefix with an offset (`m_nDA8`) and locals named after frame offsets
  (`txd10`) matched none of its patterns; a second scan for any name ending in 2-4 hex digits, less libGTASA's and the
  SDKs' names, found those two and nothing else.
- **Only the allowed sources.** Names for psGlobalType's PC members and for CCam's PC-only members were first taken from
  memory of the RenderWare skeleton and of Vice City's CCam. Neither can be checked here and Vice City isn't an allowed
  source (CONTRIBUTING.md), so both were replaced by names from the PC code's own use.
- **asm/ is out of scope.** The SecuROM and HASP code stays asm (#2745); its `unk_`/`sub_` labels aren't src/'s.

## Next

- docs/decompiling.md still mentions some old names (nullsub_367, nullsub_409, nullsub_449,
  InitUnknownRenderingSubsystem, UNK_MACRO_51B850, field_DA0, bUnknown117, CUserTracksStuff) in dated findings; the
  "(was ...)" comments in src/ lead from them to the new names.
