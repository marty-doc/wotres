# gui.mods.mod_m_vegetation_cleaner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.mods.mod_m_vegetation_cleaner
- **Objects:** 295
- **Updated:** 2026-12-02 11:14:43

## Objects

### gui.mods.mod_m_vegetation_cleaner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mods/mod_m_vegetation_cleaner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AreaDestructibles", 
    "BigWorld", 
    "CHECK_INTERVAL", 
    "PlayerAvatar", 
    "SLEEP_INTERVAL", 
    "_apply_chunk", 
    "_apply_loaded_chunks", 
    "_callback_id", 
    "_cancel_callback", 
    "_chunk_indices", 
    "_get_chunk_indices", 
    "_is_alive", 
    "_is_on_arena", 
    "_last_mode", 
    "_last_space_id", 
    "_processed_chunks", 
    "_running", 
    "_schedule", 
    "_start", 
    "_stop", 
    "_tick", 
    "_vegcam_on_enter", 
    "_vegcam_on_leave", 
    "vegetation_off", 
    "vegetation_on"
  ]
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.CHECK_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar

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

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Resources and Configuration

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__clearTimedOutShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, callback, waitCallsLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__destroyGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__doCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doCmdMethod, cmd, callback, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, enableAiming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__dumpVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getLeftTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, isFocused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__gunDamagedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__initGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__initGunRotator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Turrets and Guns

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Maps and Environment, Entities and Components, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__makeScreenShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** User Interface, Entities and Components, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onInitStepCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onTimedOutCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__processVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__processVehicleEquipments

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__reloadGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__reportClientStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__reportLag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__setIsOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onArena)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__showTimedOutShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__startGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__startWaitingForCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__startWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__tryChargeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chargeActionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__tryShootCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** User Interface, Entities and Components, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__updateVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__updateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__verifyShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, resetControllers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt2Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt3Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt4

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, int4, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdIntArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, arr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdIntArrStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, intArr, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdIntStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdNoArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._m_beams_enemy_guns_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._m_beams_enemy_guns_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mautorepair_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mautorepair_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mod_mring_xray50m_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mod_mring_xray50m_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mtvm_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mtvm_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._vegcam_original_enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._vegcam_original_leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.activateGoodie

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Store and Purchases

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.addBotToArena

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.addBotToArenaEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleTypeName, team, *moduleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.addOrRemoveMarkerTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.aimingInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.autoAim

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.autoAimVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.banUnbanUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.battleEventsSummary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, summary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.beforeSetupUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.canMakeDualShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.cancelChargeCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.cancelShootingCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.cancelWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.change_rank_xp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.consistentMatrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.controlAnotherVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.deviceStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.dropStopUntilFireMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.enableOwnVehicleAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.enableServerAim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.enemySPGHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.enemySPGShotSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shooterPosition, targetPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.explodeProjectile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.fireInVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.flGetAbilitiesProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.followTeamID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getAttachedVehicleTurretMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Turrets and Guns

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getForcedGuiControlModeFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehicleHullAimingPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehicleMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehiclePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehicleShotDispersionAngle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehicleSpeeds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehicleStabilisedMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getVehicleAttached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Controls and Input

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.handleVehicleCollidedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehA, vehB, hitPt, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.hasBonusCap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.hotReloadCGF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.inCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.initCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.initSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isDisableRespawnMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isOnArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isOwnBarrelUnderWater

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Maps and Environment, Entities and Components, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isPlayerInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isSimulationSceneActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isSynchronized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isVehicleAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isVehicleDrowning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isVehicleMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isVehicleOverturned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isVehiclesColorized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isWaitingForShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.killEngine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.leaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.loadPrerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.logBattleLoadingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.logXMPPEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intArr, strArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.magneticAutoAimTags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.makeDefaultAvatarShotParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.makeDenunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, violatorKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.makeVehicleMovementCommandByKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.messenger_onActionByServer_chat2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Entities and Components, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.modifyPlayerRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVehicleID, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.moveVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.moveVehicleByCurrentKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.muteSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMuteSounds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onAutoAimVehicleLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lossReasonFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onBattleEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onCmdResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onCmdResponseExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onCollisionWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, energy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onFrictionWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherID, frictionPoint, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onIGRTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reasonCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onLockTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, playVoiceNotifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onLoginToCellFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onObservedByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, detectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onPrereqsLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resNames, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onRandomEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onRankUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onRepairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winnerTeam, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onSightPointerEnemySpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onSightPointerInSectorChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isScanning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onSightPointerVehicleDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onSpaceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onStreamComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, streamID, desc, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** User Interface, Entities and Components, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onUnitCallOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onUnitError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.physicModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.playSoundIfNotMuted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.predictVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, code, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.processInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.projectileMover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.receiveAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.receiveBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.receiveEmptyBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _isSuccess, _data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.receiveNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Social Features and Communication

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.receivePhysicsDebugInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.redrawVehicleOnRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.reloadPlans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.replenishAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.requestAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.requestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.resetVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setClientReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setComponentsVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Detection and Visibility, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setIsObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setPlayerReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setProjectilesPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setUpdatedGoodiesSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updatedSnapshot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Store and Purchases

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setVehicleOverturned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOverturned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_isGunLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_observableTeamID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_ownVehicleAuxPhysicsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_ownVehicleGear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_ownVehicleHullAimingPitchPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_playerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.shoot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.shootDualGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showDevelopmentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, arg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showOtherVehicleDamagedDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showOwnVehicleHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showShotResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showVehicleDamageInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showVehicleError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.startResurrecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.startWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.stopSetupSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.stopTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.storeClientCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.syncVehicleAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.targetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.targetFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.teleportVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.tuneupVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.tuneupVehiclePhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pickledDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateBurnoutUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateBurnoutWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateCarriedFlagPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagIDs, positions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateDeathZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Maps and Environment, Entities and Components, User Interface, Logging and Diagnostics

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateDestroyedDevicesIsRepairing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateDrownLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, level, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateDualGunState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateDualGunStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Battle Interface and HUD

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateMultiGunCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateOverturnLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, level, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updatePersonalDeathZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, strikeDelay, launchTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Maps and Environment, Entities and Components, User Interface, Logging and Diagnostics

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, progressesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Missions and Objectives

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateResourceAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourcePointID, newAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Resources and Configuration

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateSiegeStateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateTargetVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateTargetingInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleClipReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleDeathZoneTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Maps and Environment, Entities and Components, User Interface, Timers and Scheduling

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleDestroyTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Turrets and Guns

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleOptionalDeviceStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, deviceID, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, code, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Resources and Configuration

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.userSeesWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.vehicle_onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.vehicle_onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.verifyShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.waitForPlayerChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_vegetation_cleaner.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.SLEEP_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._apply_chunk

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (space_id, chunk_id, active)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._apply_loaded_chunks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (active)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._cancel_callback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._get_chunk_indices

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (space_id, chunk_id)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._is_alive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._is_on_arena

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._last_mode

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._last_space_id

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._running

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._schedule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delay)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment, Timers and Scheduling

### gui.mods.mod_m_vegetation_cleaner._start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._stop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._tick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment, Timers and Scheduling

### gui.mods.mod_m_vegetation_cleaner._vegcam_on_enter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner._vegcam_on_leave

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.vegetation_off

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment

### gui.mods.mod_m_vegetation_cleaner.vegetation_on

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Maps and Environment

## Relationships

- gui.mods.mod_m_vegetation_cleaner - **IMPORTS** -> AreaDestructibles (Runtime module namespace reference)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> ClientChat.ClientChat (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **INHERITS** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showTracer (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.tuneupVehicle (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateMultiGunCollisions (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_isGunLocked (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.processInvitations (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.receiveBattleResults (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.killEngine (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleGunReloadTime (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_ownVehicleGear (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.deviceStates (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.activateGoodie (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.projectileMover (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setVehicleOverturned (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.initSpace (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.controlAnotherVehicle (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.targetBlur (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isVehicleAlive (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.reload (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onRandomEvent (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateGunMarker (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdIntArrStrArr (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.addBotToArena (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.waitForPlayerChoice (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.replenishAmmo (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.addBotToArenaEx (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.logXMPPEvents (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.physicModeChanged (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mtvm_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdStr (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__initGUI (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onSwitchViewpoint (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._m_beams_enemy_guns_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateResourceAmount (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateCarriedFlagPositions (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateDualGunStatus (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setProjectilesPause (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onKickedFromServer (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onLoginToCellFailed (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.battleEventsSummary (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdNoArgs (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__doCmd (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.resetVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.teleportVehicle (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_observableTeamID (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mtvm_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.beforeSetupUpdate (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onAction (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.requestAccountStats (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.handleKey (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.logBattleLoadingFinished (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt3Str (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onBecomePlayer (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.leaveArena (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showVehicleDamageInfo (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_playerVehicleID (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.shootDualGun (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.selectPlayer (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt4 (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt3 (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt2Str (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateQuestProgress (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateTargetVehicleID (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.enemySPGShotSound (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.syncVehicleAttrs (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._m_beams_enemy_guns_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setComponentsVisibility (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onUnitCallOk (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onIGRTypeChanged (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.cancelChargeCB (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.makeDenunciation (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleSettings (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.shoot (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onTokenReceived (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isVehiclesColorized (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.reloadPlans (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._vegcam_original_leave (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onAutoAimVehicleLost (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.enableServerAim (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.cancelWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.handleKeyEvent (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.initCompleted (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.loadPrerequisites (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateOverturnLevel (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateTargetingInfo (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateDualGunState (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isWaitingForShot (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onObservedByEnemy (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__startGUI (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.storeClientCtx (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.canMakeDualShot (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isVehicleMoving (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isDisableRespawnMode (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onCmdResponse (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateSiegeStateStatus (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleAmmoStates (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.prerequisites (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onUnitError (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.vehicle_onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isObserver (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showDevelopmentInfo (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onCollisionWithVehicle (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.muteSounds (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onKickedFromArena (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isVehicleOverturned (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.magneticAutoAimTags (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehicleSpeeds (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.dropStopUntilFireMode (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdIntStr (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.requestToken (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.tuneupVehiclePhysics (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onSightPointerEnemySpotted (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onBecomeNonPlayer (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onPrereqsLoaded (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isOwnBarrelUnderWater (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.flGetAbilitiesProperties (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showVehicleError (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onSightPointerVehicleDetected (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.receiveNotification (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.verifyShooting (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onRankUpdated (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onRoundFinished (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.stopSetupSelection (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.consistentMatrices (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.userSeesWorld (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt2 (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleDestroyTimer (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isSimulationSceneActive (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.moveVehicle (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.change_rank_xp (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleHealth (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setPlayerReadyToBattle (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.enemySPGHit (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.receiveEmptyBattleResults (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getVehicleAttached (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdInt (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onSpaceLoaded (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehicleMatrix (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.modifyPlayerRelations (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.playSoundIfNotMuted (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateBurnoutUnavailable (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onLockTarget (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showOwnVehicleHitDirection (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.addOrRemoveMarkerTo (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onSightPointerInSectorChanged (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateDrownLevel (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onEnterWorld (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onDynamicComponentCreated (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.vehicle_onAppearanceReady (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.autoAimVehicle (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.followTeamID (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateVehicleClipReloadTime (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.stopTracer (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.inCharge (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.cancelShootingCB (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.targetFocus (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._vegcam_original_enter (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehiclePosition (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.fireInVehicle (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.explodeProjectile (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.autoAim (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.target (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.hotReloadCGF (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.showShotResults (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.receivePhysicsDebugInfo (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.predictVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._update (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateAvatarPrivateStats (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.aimingInfo (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isSynchronized (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isOnArena (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onCmdResponseExt (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onRepairPointAction (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.hasBonusCap (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onVehicleChanged (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setClientReady (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdStrArr (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.setIsObserver (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.banUnbanUser (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.redrawVehicleOnRespawn (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateArena (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onFrictionWithVehicle (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.update (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onBattleEvents (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.receiveAccountStats (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onStreamComplete (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.startResurrecting (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._doCmdIntArr (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.vehicles (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isPlayerInSquad (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.isVehicleDrowning (Runtime property descriptor)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar.updateBurnoutWarning (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_vegetation_cleaner.PlayerAvatar._PlayerAvatar__reportLag (Runtime class dictionary)
- gui.mods.mod_m_vegetation_cleaner - **IMPORTS** -> BigWorld (Runtime module namespace reference)