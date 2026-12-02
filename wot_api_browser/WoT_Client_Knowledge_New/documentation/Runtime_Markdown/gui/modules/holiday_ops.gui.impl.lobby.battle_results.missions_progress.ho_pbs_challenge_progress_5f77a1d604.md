# holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress
- **Objects:** 295
- **Updated:** 2026-12-02 11:19:12

## Objects

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/battle_results/missions_progress/ho_pbs_challenge_progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "BATTLE_PROGRESS_CATEGORY", 
    "CGF", 
    "Cumulativable", 
    "HOObjects", 
    "HangarCameraSystem", 
    "HoPbsChallengesProgressModel", 
    "HoPbsQuestProgressModel", 
    "IEventsCache", 
    "IHangarSpace", 
    "IProgressionCategoryPresenter", 
    "ISettingsCore", 
    "NewYearStorageKeys", 
    "NyChallengeTokenTooltip", 
    "NyGiftMachineTokenTooltip", 
    "ProgressPresenterEntry", 
    "QuestHelper", 
    "QuestTypes", 
    "R", 
    "StageModel", 
    "TokenType", 
    "ViewComponent", 
    "_HoPbsChallengeProgressPresenter", 
    "_ProgressInfo", 
    "_error", 
    "_getRewardQuestIDFromQuestsProgress", 
    "_groupProgressInfoByStages", 
    "_makeProgressInfos", 
    "_packBonusModels", 
    "_packCumulativeProgress", 
    "_packQuestModelFromBattleResults", 
    "_packQuestModelFromCache", 
    "_packStageModels", 
    "_tokensMap", 
    "absolute_import", 
    "backportTooltipDecorator", 
    "defaultdict", 
    "dependency", 
    "fillViewModelsArray", 
    "getBattleResults", 
    "getCelebrityQuestBonusesByFullQuestID", 
    "instance", 
    "isQuestCompleted", 
    "logging", 
    "namedtuple", 
    "packHoChallengeBonuses", 
    "parseHoChallengeQuestsParams", 
    "registerHoPbsProgressionPresenter", 
    "registerProgressionPresenter", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.BATTLE_PROGRESS_CATEGORY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HO_CHALLENGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.BATTLE_PROGRESS_CATEGORY", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Cumulativable__getCurrentBattleProgDiff", 
    "_Cumulativable__getProgDiff", 
    "_Cumulativable__isProgressCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_parseProgress", 
    "getBonusData", 
    "getKey", 
    "getProgressPerGroup", 
    "getTotalValue", 
    "getUserString"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__getCurrentBattleProgDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curProg, prevProg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__getProgDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curProg, prevProg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._parseProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curProgData, prevProgData, isCurrentProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getProgressPerGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HOObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "ActiveCameraAccess", 
    "ActiveCameraIterate", 
    "CameraAccess", 
    "CameraActivated", 
    "CameraFlightAccess", 
    "CameraIterate", 
    "DofAccess", 
    "FlyByAccess", 
    "FovAccess", 
    "IdleAccess", 
    "OrbitAccess", 
    "OrbitActivated", 
    "OrbitIterate", 
    "ParallaxAccess", 
    "Reactions", 
    "ShiftAccess", 
    "TransformAccess", 
    "VehicleToCameraAlignmentAccess", 
    "_HangarCameraSystem__activateDOF", 
    "_HangarCameraSystem__calculateDynamicFov", 
    "_HangarCameraSystem__deactivateCameraComponents", 
    "_HangarCameraSystem__handleLobbyViewMouseEvent", 
    "_HangarCameraSystem__interpolateDOF", 
    "_HangarCameraSystem__interpolateFOV", 
    "_HangarCameraSystem__normaliseAngle", 
    "_HangarCameraSystem__onCameraSwitched", 
    "_HangarCameraSystem__onFlybyFinished", 
    "_HangarCameraSystem__onSetFovSetting", 
    "_HangarCameraSystem__setCameraShift", 
    "_HangarCameraSystem__setupCamera", 
    "_HangarCameraSystem__setupFlightParams", 
    "_HangarCameraSystem__startFlight", 
    "_HangarCameraSystem__switchByCameraName", 
    "_hangarSpace", 
    "_settingsCore", 
    "activateCamera", 
    "activateCameraFlyby", 
    "cameraExists", 
    "deactivateCameraFlyby", 
    "enableMovementByMouse", 
    "enablePlatoonMode", 
    "findCameraGameObjectByName", 
    "getCameraFlyBy", 
    "getCurrentCameraName", 
    "isCameraAdded", 
    "isCameraSwitching", 
    "moveCamera", 
    "onCameraAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onOrbitCameraActivated", 
    "resetCameraTarget", 
    "setDOFParams", 
    "setMinDist", 
    "switchByCameraName", 
    "switchToTank", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__activateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setupCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, prevCameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__startFlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMatrix, targetMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.activateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.activateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.cameraExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.deactivateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.enablePlatoonMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Camera and View, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.findCameraGameObjectByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.getCameraFlyBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.getCurrentCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.isCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.isCameraSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.moveCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onOrbitCameraActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.resetCameraTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.setDOFParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.setMinDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.switchToTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

**Additional Topics:** Battle Logic, Camera and View, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getStages", 
    "getStagesType", 
    "onNavigate", 
    "setStages"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.getStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.getStagesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.setStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getDescription", 
    "getEarned", 
    "getIconKey", 
    "getIsCumulative", 
    "getTotalProgress", 
    "setCurrentProgress", 
    "setDescription", 
    "setEarned", 
    "setIconKey", 
    "setIsCumulative", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getIsCumulative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setIsCumulative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Camera and View, Battle Logic, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NewYearStorageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BOOL_FLAGS", 
    "NY_INTRO_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyChallengeTokenTooltip__celebritySceneController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ProgressPresenterEntry(progressFilter, presenter)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "presenter", 
    "progressFilter"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ProgressPresenterEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ProgressPresenterEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry.presenter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry.progressFilter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "COMMANDER", 
    "DAY", 
    "DECAL", 
    "DIGIT_SEPARATOR", 
    "FULL_REWARD", 
    "FULL_SEAL", 
    "FULL_SEAL_TOKEN", 
    "INSCRIPTION", 
    "MARATHON_MASTERY_PREFIX", 
    "MARATHON_PREFIX", 
    "PREFIX", 
    "QUEST", 
    "QUEST_IDS", 
    "QUEST_TYPES", 
    "REROLL", 
    "REROLL_TOKEN", 
    "REWARD", 
    "REWARDS", 
    "SEAL", 
    "SEAL_TOKEN", 
    "SEPARATOR", 
    "STYLE", 
    "TYPE", 
    "_CelebrityQuestTokenParts__splitQuestID", 
    "getFullQuestIDSortKey", 
    "getFullQuestInfo", 
    "getFullQuestOrderInfo", 
    "getTypeFromFullQuestID", 
    "isBattleQuestID", 
    "isCelebrityFullQuestID", 
    "isDayQuestID", 
    "isRerollQuestsID", 
    "isRewardQuestID", 
    "makeQuestID", 
    "makeQuestIDFromDigits", 
    "makeQuestIDFromFullQuestID", 
    "makeQuestRerollToken", 
    "makeQuestRerollTokenByFullQuestID", 
    "makeRewardsQuestIDFromFullQuestID", 
    "makeRewardsQuestIDFromQuestID", 
    "makeUpcomingRewardsQuestID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper._CelebrityQuestTokenParts__splitQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestIDSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestOrderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getTypeFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isBattleQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isCelebrityFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isDayQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isRerollQuestsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isRewardQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestIDFromDigits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeNum, questNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestRerollTokenByFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeRewardsQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeRewardsQuestIDFromQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeUpcomingRewardsQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DILIGENCE", 
    "SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getQuests", 
    "getQuestsType", 
    "setBonuses", 
    "setQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.setQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.TokenType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MASTERY", 
    "SIMPLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.TokenType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.TokenType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_HoPbsChallengeProgressPresenter__hangarSpace", 
    "_HoPbsChallengeProgressPresenter__moveToChallenge", 
    "_HoPbsChallengeProgressPresenter__settingsCore", 
    "_HoPbsChallengeProgressPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._HoPbsChallengeProgressPresenter__moveToChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._HoPbsChallengeProgressPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ProgressInfo(quest, pPrev, pCur, isReset, isCompleted, qNum, qType)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isCompleted", 
    "isReset", 
    "pCur", 
    "pPrev", 
    "qNum", 
    "qType", 
    "quest"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ProgressInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ProgressInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.isCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.isReset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.pCur

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.pPrev

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.qNum

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.qType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.quest

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._getRewardQuestIDFromQuestsProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._groupProgressInfoByStages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pInfoByQids)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._makeProgressInfos

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questsProgress)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._packBonusModels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stage, stageModel, tooltipsData, pCntByQNum, questsProgress)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._packCumulativeProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pInfo, questModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._packQuestModelFromBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._packQuestModelFromCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._packStageModels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questsProgress, pInfos, pCntByQNum)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.backportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltipItemsName=_tooltips, dataExtractor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Python API and Object Model

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.defaultdict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.getBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.getCelebrityQuestBonusesByFullQuestID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.instance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (class_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.isQuestCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, pPrev, pCur)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.packHoChallengeBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.parseHoChallengeQuestsParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.registerHoPbsProgressionPresenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.registerProgressionPresenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questCategory, itemClsTuplesList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

## Relationships

- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress - **IMPORTS** -> CGF (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.getViewAlias (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.getPathToResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._HoPbsChallengeProgressPresenter__moveToChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._HoPbsChallengeProgressPresenter__updateModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.TokenType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.TokenType - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.TokenType._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.start (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getProgressPerGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getUserString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getBonusData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getTotalValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__getProgDiff (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__isProgressCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__getCurrentBattleProgDiff (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._parseProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HOObjects - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getQuestsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getBonusesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.setQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.setBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getIconKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setEarned (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getIsCumulative (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getEarned (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setIconKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setIsCumulative (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setTotalProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setCurrentProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getCurrentProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getTotalProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.BATTLE_PROGRESS_CATEGORY - **INHERITS** -> constants.BATTLE_PROGRESS_CATEGORY (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.BATTLE_PROGRESS_CATEGORY - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry.progressFilter (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry.presenter (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.defaultdict - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.defaultdict.copy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NewYearStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.setMinDist (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.activateCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.cameraExists (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.moveCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.tick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.switchToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.getStages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.getStagesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.setStages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.isCompleted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.qNum (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.pCur (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.quest (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.isReset (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.pPrev (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.qType (Runtime property descriptor)