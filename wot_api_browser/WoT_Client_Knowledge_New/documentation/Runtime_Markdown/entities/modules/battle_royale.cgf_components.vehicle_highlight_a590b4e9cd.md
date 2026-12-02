# battle_royale.cgf_components.vehicle_highlight

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/battle_royale.cgf_components.vehicle_highlight
- **Objects:** 282
- **Updated:** 2026-12-02 10:57:32

## Objects

### battle_royale.cgf_components.vehicle_highlight

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/cgf_components/vehicle_highlight.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CTRL_MODES", 
    "CTRL_MODE_NAME", 
    "GenericComponents", 
    "IS_CLIENT", 
    "PlayerAvatar", 
    "VehicleHighlightSystem", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 299, 
  "attribute_names": [
    "_PlayerAvatar__applyTimeAndWeatherSettings", 
    "_PlayerAvatar__cancelWaitingForCharge", 
    "_PlayerAvatar__cantMoveCriticals", 
    "_PlayerAvatar__cantShootCriticals", 
    "_PlayerAvatar__clearTimedOutShooting", 
    "_PlayerAvatar__controlAnotherVehicleAfteraction", 
    "_PlayerAvatar__controlAnotherVehicleWait", 
    "_PlayerAvatar__couldToggleGUIVisibility", 
    "_PlayerAvatar__createFakeCameraMatrix", 
    "_PlayerAvatar__damageInfoCriticals", 
    "_PlayerAvatar__damageInfoDestructions", 
    "_PlayerAvatar__damageInfoHealings", 
    "_PlayerAvatar__damageInfoNoNotification", 
    "_PlayerAvatar__destroyGUI", 
    "_PlayerAvatar__doCmd", 
    "_PlayerAvatar__doSetForcedGuiControlMode", 
    "_PlayerAvatar__dumpVehicleState", 
    "_PlayerAvatar__dynamicObjectsCache", 
    "_PlayerAvatar__getAdditiveShotDispersionFactor", 
    "_PlayerAvatar__getBattleEventsAdditionalData", 
    "_PlayerAvatar__getDetailedVehicleDescriptor", 
    "_PlayerAvatar__getLeftTime", 
    "_PlayerAvatar__getRequestID", 
    "_PlayerAvatar__getSoundTypeForTracks", 
    "_PlayerAvatar__guiSetTargetInFocus", 
    "_PlayerAvatar__gunDamagedSound", 
    "_PlayerAvatar__initGUI", 
    "_PlayerAvatar__initGunRotator", 
    "_PlayerAvatar__isGuiCtrlModeMovingDisabled", 
    "_PlayerAvatar__isOwnBarrelUnderWater", 
    "_PlayerAvatar__isOwnVehicleSwitchingSiegeMode", 
    "_PlayerAvatar__makeScreenShot", 
    "_PlayerAvatar__onAction", 
    "_PlayerAvatar__onArenaPeriodChange", 
    "_PlayerAvatar__onArenaVehicleKilled", 
    "_PlayerAvatar__onInitStepCompleted", 
    "_PlayerAvatar__onSetOwnVehicleAuxPhysicsData", 
    "_PlayerAvatar__onSiegeStateUpdated", 
    "_PlayerAvatar__onStreamCompletePredef", 
    "_PlayerAvatar__onTimedOutCharge", 
    "_PlayerAvatar__onVehicleInfoAddedForStartVisual", 
    "_PlayerAvatar__onVehiclesListUpdatedForStartVisual", 
    "_PlayerAvatar__playOwnVehicleAutorotationSound", 
    "_PlayerAvatar__processVehicleAmmo", 
    "_PlayerAvatar__processVehicleEquipments", 
    "_PlayerAvatar__reloadGUI", 
    "_PlayerAvatar__reportClientStats", 
    "_PlayerAvatar__reportLag", 
    "_PlayerAvatar__setIsOnArena", 
    "_PlayerAvatar__showDamageIconAndPlaySound", 
    "_PlayerAvatar__showTimedOutShooting", 
    "_PlayerAvatar__startGUI", 
    "_PlayerAvatar__startVehicleVisual", 
    "_PlayerAvatar__startWaitingForCharge", 
    "_PlayerAvatar__startWaitingForShot", 
    "_PlayerAvatar__tryChargeCallback", 
    "_PlayerAvatar__tryShootCallback", 
    "_PlayerAvatar__updateConsumablesProcessors", 
    "_PlayerAvatar__updateCruiseControlPanel", 
    "_PlayerAvatar__updateVehicleSetting", 
    "_PlayerAvatar__updateVehicleStatus", 
    "_PlayerAvatar__verifyShooting", 
    "_PlayerAvatar__waitVehicleInfoForStartVisual", 
    "_chunk_destruction_lifecycle_v7", 
    "_doCmdInt", 
    "_doCmdInt2", 
    "_doCmdInt2Str", 
    "_doCmdInt3", 
    "_doCmdInt3Str", 
    "_doCmdInt4", 
    "_doCmdIntArr", 
    "_doCmdIntArrStrArr", 
    "_doCmdIntStr", 
    "_doCmdNoArgs", 
    "_doCmdStr", 
    "_doCmdStrArr", 
    "_m_beams_enemy_guns_enter_world_hook_installed", 
    "_m_beams_enemy_guns_leave_world_hook_installed", 
    "_m_beams_enemy_guns_original_on_enter_world", 
    "_m_beams_enemy_guns_original_on_leave_world", 
    "_m_showtracer_lifecycle_patched", 
    "_m_showtracer_patched", 
    "_mautorepair_original_on_enter_world", 
    "_mautorepair_original_on_leave_world", 
    "_mod_mring_xray50m_original_on_enter_world", 
    "_mod_mring_xray50m_original_on_leave_world", 
    "_mtvm_original_on_enter_world", 
    "_mtvm_original_on_leave_world", 
    "_update", 
    "_vegcam_original_enter", 
    "_vegcam_original_leave", 
    "activateGoodie", 
    "addBotToArena", 
    "addBotToArenaEx", 
    "addOrRemoveMarkerTo", 
    "aimingInfo", 
    "appLoader", 
    "autoAim", 
    "autoAimVehicle", 
    "banUnbanUser", 
    "battleEventsSummary", 
    "beforeSetupUpdate", 
    "bwProto", 
    "canMakeDualShot", 
    "cancelChargeCB", 
    "cancelShootingCB", 
    "cancelWaitingForShot", 
    "change_rank_xp", 
    "connectionMgr", 
    "consistentMatrices", 
    "controlAnotherVehicle", 
    "deviceStates", 
    "dropStopUntilFireMode", 
    "enableOwnVehicleAutorotation", 
    "enableServerAim", 
    "enemySPGHit", 
    "enemySPGShotSound", 
    "explodeProjectile", 
    "fireInVehicle", 
    "flGetAbilitiesProperties", 
    "followTeamID", 
    "getAttachedVehicleTurretMatrix", 
    "getForcedGuiControlModeFlags", 
    "getOwnVehicleHullAimingPitch", 
    "getOwnVehicleMatrix", 
    "getOwnVehiclePosition", 
    "getOwnVehicleShotDispersionAngle", 
    "getOwnVehicleSpeeds", 
    "getOwnVehicleStabilisedMatrix", 
    "getVehicleAttached", 
    "getVehicleDescriptor", 
    "guiSessionProvider", 
    "handleKey", 
    "handleKeyEvent", 
    "handleVehicleCollidedVehicle", 
    "hasBonusCap", 
    "hotReloadCGF", 
    "inCharge", 
    "initCompleted", 
    "initSpace", 
    "isDisableRespawnMode", 
    "isForcedGuiControlMode", 
    "isObserver", 
    "isOnArena", 
    "isOwnBarrelUnderWater", 
    "isPlayerInSquad", 
    "isSimulationSceneActive", 
    "isSynchronized", 
    "isVehicleAlive", 
    "isVehicleDrowning", 
    "isVehicleMoving", 
    "isVehicleOverturned", 
    "isVehiclesColorized", 
    "isWaitingForShot", 
    "killEngine", 
    "leaveArena", 
    "loadPrerequisites", 
    "lobbyContext", 
    "logBattleLoadingFinished", 
    "logXMPPEvents", 
    "magneticAutoAimTags", 
    "makeDefaultAvatarShotParams", 
    "makeDenunciation", 
    "makeVehicleMovementCommandByKeys", 
    "messenger_onActionByServer_chat2", 
    "modifyPlayerRelations", 
    "moveVehicle", 
    "moveVehicleByCurrentKeys", 
    "muteSounds", 
    "onAutoAimVehicleLost", 
    "onBattleEvents", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCmdResponse", 
    "onCmdResponseExt", 
    "onCollisionWithVehicle", 
    "onDynamicComponentCreated", 
    "onEnterWorld", 
    "onFrictionWithVehicle", 
    "onIGRTypeChanged", 
    "onKickedFromArena", 
    "onKickedFromServer", 
    "onLeaveWorld", 
    "onLockTarget", 
    "onLoginToCellFailed", 
    "onObservedByEnemy", 
    "onPrereqsLoaded", 
    "onRandomEvent", 
    "onRankUpdated", 
    "onRepairPointAction", 
    "onRoundFinished", 
    "onSightPointerEnemySpotted", 
    "onSightPointerInSectorChanged", 
    "onSightPointerVehicleDetected", 
    "onSpaceLoaded", 
    "onStreamComplete", 
    "onSwitchViewpoint", 
    "onTokenReceived", 
    "onUnitCallOk", 
    "onUnitError", 
    "onVehicleChanged", 
    "physicModeChanged", 
    "playSoundIfNotMuted", 
    "predictVehicleSetting", 
    "prerequisites", 
    "processInvitations", 
    "projectileMover", 
    "receiveAccountStats", 
    "receiveBattleResults", 
    "receiveEmptyBattleResults", 
    "receiveNotification", 
    "receivePhysicsDebugInfo", 
    "redrawVehicleOnRespawn", 
    "reload", 
    "reloadPlans", 
    "replenishAmmo", 
    "requestAccountStats", 
    "requestToken", 
    "resetVehicleAmmo", 
    "selectPlayer", 
    "setClientReady", 
    "setComponentsVisibility", 
    "setForcedGuiControlMode", 
    "setIsObserver", 
    "setPlayerReadyToBattle", 
    "setProjectilesPause", 
    "setUpdatedGoodiesSnapshot", 
    "setVehicleOverturned", 
    "set_isGunLocked", 
    "set_observableTeamID", 
    "set_ownVehicleAuxPhysicsData", 
    "set_ownVehicleGear", 
    "set_ownVehicleHullAimingPitchPacked", 
    "set_playerVehicleID", 
    "settingsCore", 
    "shoot", 
    "shootDualGun", 
    "showDevelopmentInfo", 
    "showOtherVehicleDamagedDevices", 
    "showOwnVehicleHitDirection", 
    "showShotResults", 
    "showTracer", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "startResurrecting", 
    "startWaitingForShot", 
    "statsCollector", 
    "stopSetupSelection", 
    "stopTracer", 
    "storeClientCtx", 
    "syncVehicleAttrs", 
    "target", 
    "targetBlur", 
    "targetFocus", 
    "teleportVehicle", 
    "tuneupVehicle", 
    "tuneupVehiclePhysics", 
    "update", 
    "updateArena", 
    "updateAvatarPrivateStats", 
    "updateBurnoutUnavailable", 
    "updateBurnoutWarning", 
    "updateCarriedFlagPositions", 
    "updateDeathZoneWarningNotification", 
    "updateDestroyedDevicesIsRepairing", 
    "updateDrownLevel", 
    "updateDualGunState", 
    "updateDualGunStatus", 
    "updateGunMarker", 
    "updateIsOtherVehicleDamagedDevicesVisible", 
    "updateMultiGunCollisions", 
    "updateOverturnLevel", 
    "updatePersonalDeathZoneWarningNotification", 
    "updateQuestProgress", 
    "updateResourceAmount", 
    "updateSiegeStateStatus", 
    "updateTargetVehicleID", 
    "updateTargetingInfo", 
    "updateVehicleAmmo", 
    "updateVehicleAmmoStates", 
    "updateVehicleClipReloadTime", 
    "updateVehicleDeathZoneTimer", 
    "updateVehicleDestroyTimer", 
    "updateVehicleGunReloadTime", 
    "updateVehicleHealth", 
    "updateVehicleOptionalDeviceStatus", 
    "updateVehicleQuickShellChanger", 
    "updateVehicleSetting", 
    "updateVehicleSettings", 
    "userSeesWorld", 
    "vehicle_onAppearanceReady", 
    "vehicle_onLeaveWorld", 
    "vehicles", 
    "verifyShooting", 
    "waitForPlayerChoice"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "ClientChat.ClientChat", 
    "avatar_components.CombatEquipmentManager.CombatEquipmentManager", 
    "avatar_components.AvatarObserver.AvatarObserver", 
    "avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic", 
    "avatar_components.avatar_epic_data.AvatarEpicData", 
    "avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic", 
    "avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage", 
    "avatar_components.vehicle_removal_controller.VehicleRemovalController", 
    "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent", 
    "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
    "avatar_components.triggers_controller.TriggersController", 
    "avatar_components.visual_script_controller.VisualScriptController", 
    "avatar_components.avatar_postmortem_component.AvatarPostmortemComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__clearTimedOutShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, callback, waitCallsLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Camera and View, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__destroyGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__doCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doCmdMethod, cmd, callback, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, enableAiming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__dumpVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getLeftTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, isFocused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__gunDamagedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__initGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__initGunRotator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__makeScreenShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onInitStepCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onTimedOutCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__processVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__processVehicleEquipments

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Platform and System Integration

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reloadGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reportClientStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reportLag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__setIsOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onArena)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__showTimedOutShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startWaitingForCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__tryChargeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chargeActionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__tryShootCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__verifyShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, resetControllers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt2Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt3Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt4

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, int4, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, arr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntArrStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, intArr, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdNoArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._m_beams_enemy_guns_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._m_beams_enemy_guns_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mautorepair_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mautorepair_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mod_mring_xray50m_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mod_mring_xray50m_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mtvm_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mtvm_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._vegcam_original_enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._vegcam_original_leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.activateGoodie

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addBotToArena

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addBotToArenaEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleTypeName, team, *moduleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addOrRemoveMarkerTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.aimingInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.autoAim

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.autoAimVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.banUnbanUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.battleEventsSummary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, summary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.beforeSetupUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.canMakeDualShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelChargeCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelShootingCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.change_rank_xp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.consistentMatrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.controlAnotherVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.deviceStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.dropStopUntilFireMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enableOwnVehicleAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enableServerAim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enemySPGHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enemySPGShotSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shooterPosition, targetPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.explodeProjectile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.fireInVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.flGetAbilitiesProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.followTeamID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getAttachedVehicleTurretMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getForcedGuiControlModeFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleHullAimingPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehiclePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleShotDispersionAngle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleSpeeds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleStabilisedMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getVehicleAttached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleVehicleCollidedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehA, vehB, hitPt, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.hasBonusCap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.hotReloadCGF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.inCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.initCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.initSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isDisableRespawnMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isOnArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isOwnBarrelUnderWater

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isPlayerInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isSimulationSceneActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isSynchronized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleDrowning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleOverturned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehiclesColorized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isWaitingForShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.killEngine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.leaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.loadPrerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.logBattleLoadingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.logXMPPEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intArr, strArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.magneticAutoAimTags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeDefaultAvatarShotParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeDenunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, violatorKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeVehicleMovementCommandByKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.messenger_onActionByServer_chat2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.modifyPlayerRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVehicleID, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.moveVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.moveVehicleByCurrentKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.muteSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMuteSounds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onAutoAimVehicleLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lossReasonFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBattleEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCmdResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCmdResponseExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCollisionWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, energy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onFrictionWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherID, frictionPoint, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onIGRTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reasonCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLockTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, playVoiceNotifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLoginToCellFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onObservedByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, detectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onPrereqsLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resNames, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRandomEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRankUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRepairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winnerTeam, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerEnemySpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerInSectorChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isScanning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerVehicleDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSpaceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onStreamComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, streamID, desc, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onUnitCallOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onUnitError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.physicModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.playSoundIfNotMuted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.predictVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, code, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.processInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.projectileMover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveEmptyBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _isSuccess, _data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receivePhysicsDebugInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.redrawVehicleOnRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.reloadPlans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.replenishAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.requestAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.requestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.resetVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setClientReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setComponentsVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setIsObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setPlayerReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setProjectilesPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setUpdatedGoodiesSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updatedSnapshot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setVehicleOverturned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOverturned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_isGunLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_observableTeamID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleAuxPhysicsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleGear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleHullAimingPitchPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_playerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.shoot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.shootDualGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showDevelopmentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, arg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showOtherVehicleDamagedDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showOwnVehicleHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showShotResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showVehicleDamageInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showVehicleError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.startResurrecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.startWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.stopSetupSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.stopTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.storeClientCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.syncVehicleAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.targetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.targetFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.teleportVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.tuneupVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.tuneupVehiclePhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pickledDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateBurnoutUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateBurnoutWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateCarriedFlagPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagIDs, positions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDeathZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDestroyedDevicesIsRepairing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDrownLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, level, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDualGunState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDualGunStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateMultiGunCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateOverturnLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, level, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updatePersonalDeathZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, strikeDelay, launchTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, progressesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateResourceAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourcePointID, newAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateSiegeStateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateTargetVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateTargetingInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleClipReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleDeathZoneTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleDestroyTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleOptionalDeviceStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, deviceID, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, code, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.userSeesWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicle_onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicle_onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.verifyShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.waitForPlayerChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AvatarActivated", 
    "AvatarDeactivated", 
    "Reactions", 
    "onAdded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controlModeStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.onRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controlModeStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> ClientChat.ClientChat (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **INHERITS** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showTracer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.tuneupVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateMultiGunCollisions (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_isGunLocked (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.processInvitations (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveBattleResults (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.killEngine (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleGunReloadTime (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleGear (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.deviceStates (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.activateGoodie (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.projectileMover (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setVehicleOverturned (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.initSpace (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.controlAnotherVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.targetBlur (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleAlive (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.reload (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRandomEvent (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateGunMarker (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntArrStrArr (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addBotToArena (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.waitForPlayerChoice (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.replenishAmmo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addBotToArenaEx (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.logXMPPEvents (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.physicModeChanged (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mtvm_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdStr (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__initGUI (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSwitchViewpoint (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._m_beams_enemy_guns_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateResourceAmount (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateCarriedFlagPositions (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDualGunStatus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setProjectilesPause (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onKickedFromServer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLoginToCellFailed (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.battleEventsSummary (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdNoArgs (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__doCmd (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.resetVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.teleportVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_observableTeamID (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mtvm_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.beforeSetupUpdate (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onAction (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.requestAccountStats (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleKey (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.logBattleLoadingFinished (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt3Str (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBecomePlayer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.leaveArena (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showVehicleDamageInfo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_playerVehicleID (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.shootDualGun (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.selectPlayer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt4 (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt3 (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt2Str (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateQuestProgress (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateTargetVehicleID (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enemySPGShotSound (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.syncVehicleAttrs (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._m_beams_enemy_guns_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setComponentsVisibility (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onUnitCallOk (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onIGRTypeChanged (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelChargeCB (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeDenunciation (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleSettings (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.shoot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onTokenReceived (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehiclesColorized (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.reloadPlans (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._vegcam_original_leave (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onAutoAimVehicleLost (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enableServerAim (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleKeyEvent (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.initCompleted (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.loadPrerequisites (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateOverturnLevel (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateTargetingInfo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDualGunState (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isWaitingForShot (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onObservedByEnemy (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startGUI (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.storeClientCtx (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.canMakeDualShot (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleMoving (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isDisableRespawnMode (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCmdResponse (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateSiegeStateStatus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleAmmoStates (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.prerequisites (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onUnitError (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicle_onLeaveWorld (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isObserver (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showDevelopmentInfo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCollisionWithVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.muteSounds (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onKickedFromArena (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleOverturned (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.magneticAutoAimTags (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleSpeeds (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.dropStopUntilFireMode (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntStr (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.requestToken (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.tuneupVehiclePhysics (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerEnemySpotted (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBecomeNonPlayer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onPrereqsLoaded (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isOwnBarrelUnderWater (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.flGetAbilitiesProperties (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showVehicleError (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerVehicleDetected (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveNotification (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getVehicleDescriptor (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.verifyShooting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRankUpdated (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRoundFinished (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.stopSetupSelection (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.consistentMatrices (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.userSeesWorld (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt2 (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleDestroyTimer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isSimulationSceneActive (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.moveVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.change_rank_xp (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleHealth (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setPlayerReadyToBattle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enemySPGHit (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveEmptyBattleResults (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getVehicleAttached (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSpaceLoaded (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleMatrix (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.modifyPlayerRelations (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.playSoundIfNotMuted (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateBurnoutUnavailable (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLockTarget (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showOwnVehicleHitDirection (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addOrRemoveMarkerTo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerInSectorChanged (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDrownLevel (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onEnterWorld (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onDynamicComponentCreated (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicle_onAppearanceReady (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.autoAimVehicle (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.followTeamID (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleClipReloadTime (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.stopTracer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.inCharge (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelShootingCB (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.targetFocus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._vegcam_original_enter (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehiclePosition (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.fireInVehicle (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.explodeProjectile (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.autoAim (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.target (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.hotReloadCGF (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showShotResults (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receivePhysicsDebugInfo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.predictVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._update (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.aimingInfo (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isSynchronized (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isOnArena (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCmdResponseExt (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRepairPointAction (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.hasBonusCap (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onVehicleChanged (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setClientReady (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdStrArr (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setIsObserver (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.banUnbanUser (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.redrawVehicleOnRespawn (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateArena (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.startWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onFrictionWithVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.update (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBattleEvents (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveAccountStats (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onStreamComplete (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.startResurrecting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntArr (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicles (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isPlayerInSquad (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleDrowning (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLeaveWorld (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateBurnoutWarning (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reportLag (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.onRemoved (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.onAdded (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem - **DECLARES_METHOD** -> battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.update (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight - **IMPORTS** -> CGF (Runtime module namespace reference)
- battle_royale.cgf_components.vehicle_highlight - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- battle_royale.cgf_components.vehicle_highlight - **IMPORTS** -> BigWorld (Runtime module namespace reference)