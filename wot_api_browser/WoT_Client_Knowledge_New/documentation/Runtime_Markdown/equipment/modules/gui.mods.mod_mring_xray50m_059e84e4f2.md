# gui.mods.mod_mring_xray50m

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.mods.mod_mring_xray50m
- **Objects:** 295
- **Updated:** 2026-12-02 11:14:43

## Objects

### gui.mods.mod_mring_xray50m

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mods/mod_mring_xray50m.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BattleTankCircle", 
    "BigWorld", 
    "Math", 
    "PlayerAvatar", 
    "_mod_mring_xray50m_on_enter_world", 
    "_mod_mring_xray50m_on_leave_world", 
    "mod_mring_xray50m"
  ]
}

**Additional Topics:** User Interface

### gui.mods.mod_mring_xray50m.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.mods.mod_mring_xray50m.BattleTankCircle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AREA_SIZE", 
    "CHECK_INTERVAL", 
    "COLOR_GREEN", 
    "HIDDEN_CAMERA_MODES", 
    "OVER_TERRAIN_HEIGHT", 
    "RADIUS", 
    "UPDATE_INTERVAL", 
    "VISUAL_PATH", 
    "_create_circle", 
    "_deactivate", 
    "_get_camera_mode", 
    "_get_player_vehicle", 
    "_is_vehicle_alive", 
    "_on_period_change", 
    "_read_flag", 
    "_schedule", 
    "_start_loop", 
    "_stop_loop", 
    "_tick", 
    "_update_visibility", 
    "attach", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.BattleTankCircle._create_circle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.BattleTankCircle._deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.BattleTankCircle._get_camera_mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Camera and View, User Interface

### gui.mods.mod_mring_xray50m.BattleTankCircle._get_player_vehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.mods.mod_mring_xray50m.BattleTankCircle._is_vehicle_alive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.mods.mod_mring_xray50m.BattleTankCircle._on_period_change

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Documentation:**

Start updates only during an active battle.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.BattleTankCircle._read_flag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.BattleTankCircle._schedule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, User Interface, Timers and Scheduling, Vehicles

### gui.mods.mod_mring_xray50m.BattleTankCircle._start_loop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.BattleTankCircle._stop_loop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.BattleTankCircle._tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, User Interface, Timers and Scheduling, Vehicles

### gui.mods.mod_mring_xray50m.BattleTankCircle._update_visibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, Detection and Visibility, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.BattleTankCircle.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Documentation:**

Attach the mod to the player and arena.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.BattleTankCircle.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Documentation:**

Unsubscribe from arena events and stop the mod.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar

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

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__clearTimedOutShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, callback, waitCallsLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__destroyGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__doCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doCmdMethod, cmd, callback, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, enableAiming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__dumpVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getLeftTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Vehicle Physics and Movement

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, isFocused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__gunDamagedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__initGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__initGunRotator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__makeScreenShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** User Interface, Entities and Components

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onInitStepCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onTimedOutCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__processVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__processVehicleEquipments

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reloadGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reportClientStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reportLag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__setIsOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onArena)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__showTimedOutShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startWaitingForCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__tryChargeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chargeActionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__tryShootCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** User Interface, Entities and Components

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__verifyShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, resetControllers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt2Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt3Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt4

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, int4, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, arr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntArrStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, intArr, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdNoArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._m_beams_enemy_guns_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._m_beams_enemy_guns_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._mautorepair_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._mautorepair_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._mod_mring_xray50m_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._mod_mring_xray50m_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._mtvm_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._mtvm_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._vegcam_original_enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar._vegcam_original_leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.activateGoodie

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.mods.mod_mring_xray50m.PlayerAvatar.addBotToArena

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.addBotToArenaEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleTypeName, team, *moduleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.addOrRemoveMarkerTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD

### gui.mods.mod_mring_xray50m.PlayerAvatar.aimingInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.autoAim

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.autoAimVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.banUnbanUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.battleEventsSummary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, summary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.beforeSetupUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.canMakeDualShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.cancelChargeCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.cancelShootingCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.cancelWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.change_rank_xp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.consistentMatrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.controlAnotherVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.deviceStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.dropStopUntilFireMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.enableOwnVehicleAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.enableServerAim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.enemySPGHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.enemySPGShotSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shooterPosition, targetPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.explodeProjectile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.fireInVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.flGetAbilitiesProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.followTeamID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.getAttachedVehicleTurretMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.getForcedGuiControlModeFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleHullAimingPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehiclePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleShotDispersionAngle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleSpeeds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleStabilisedMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.getVehicleAttached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.getVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### gui.mods.mod_mring_xray50m.PlayerAvatar.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Controls and Input

### gui.mods.mod_mring_xray50m.PlayerAvatar.handleVehicleCollidedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehA, vehB, hitPt, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.hasBonusCap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.hotReloadCGF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.inCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.initCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.initSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.isDisableRespawnMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.isForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.isOnArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.isOwnBarrelUnderWater

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### gui.mods.mod_mring_xray50m.PlayerAvatar.isPlayerInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.isSimulationSceneActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.isSynchronized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleDrowning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleOverturned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.isVehiclesColorized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.isWaitingForShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.killEngine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.leaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.loadPrerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.logBattleLoadingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.logXMPPEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intArr, strArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.magneticAutoAimTags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.makeDefaultAvatarShotParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.makeDenunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, violatorKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.makeVehicleMovementCommandByKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_mring_xray50m.PlayerAvatar.messenger_onActionByServer_chat2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.modifyPlayerRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVehicleID, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.moveVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.moveVehicleByCurrentKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.muteSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMuteSounds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onAutoAimVehicleLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lossReasonFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.onBattleEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onCmdResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onCmdResponseExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onCollisionWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, energy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onFrictionWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherID, frictionPoint, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_mring_xray50m.PlayerAvatar.onIGRTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reasonCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onLockTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, playVoiceNotifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onLoginToCellFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onObservedByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, detectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onPrereqsLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resNames, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onRandomEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onRankUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onRepairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winnerTeam, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerEnemySpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerInSectorChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isScanning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerVehicleDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.onSpaceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onStreamComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, streamID, desc, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** User Interface, Entities and Components

### gui.mods.mod_mring_xray50m.PlayerAvatar.onTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onUnitCallOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onUnitError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.physicModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.playSoundIfNotMuted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.predictVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, code, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.processInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.mods.mod_mring_xray50m.PlayerAvatar.projectileMover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.receiveAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.receiveBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.receiveEmptyBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _isSuccess, _data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.receiveNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.mods.mod_mring_xray50m.PlayerAvatar.receivePhysicsDebugInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics, Vehicle Physics and Movement

### gui.mods.mod_mring_xray50m.PlayerAvatar.redrawVehicleOnRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.reloadPlans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.replenishAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.requestAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.mods.mod_mring_xray50m.PlayerAvatar.requestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.mods.mod_mring_xray50m.PlayerAvatar.resetVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.setClientReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.setComponentsVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Detection and Visibility

### gui.mods.mod_mring_xray50m.PlayerAvatar.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.setIsObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.setPlayerReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.setProjectilesPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.setUpdatedGoodiesSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updatedSnapshot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.mods.mod_mring_xray50m.PlayerAvatar.setVehicleOverturned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOverturned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_isGunLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_observableTeamID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleAuxPhysicsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleGear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleHullAimingPitchPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_playerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.shoot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.shootDualGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.showDevelopmentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, arg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.showOtherVehicleDamagedDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.showOwnVehicleHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.showShotResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.showTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.showVehicleDamageInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.showVehicleError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.startResurrecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.startWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.stopSetupSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.stopTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.storeClientCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Store and Purchases

### gui.mods.mod_mring_xray50m.PlayerAvatar.syncVehicleAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.targetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.targetFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.teleportVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.tuneupVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.tuneupVehiclePhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_mring_xray50m.PlayerAvatar.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pickledDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateBurnoutUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateBurnoutWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateCarriedFlagPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagIDs, positions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateDeathZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics, Maps and Environment

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateDestroyedDevicesIsRepairing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateDrownLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, level, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateDualGunState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateDualGunStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Battle Interface and HUD

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateMultiGunCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateOverturnLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, level, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updatePersonalDeathZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, strikeDelay, launchTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics, Maps and Environment

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, progressesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateResourceAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourcePointID, newAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateSiegeStateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateTargetVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateTargetingInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleClipReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleDeathZoneTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Timers and Scheduling

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleDestroyTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Timers and Scheduling

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleOptionalDeviceStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, deviceID, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, code, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.userSeesWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.vehicle_onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.vehicle_onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.mods.mod_mring_xray50m.PlayerAvatar.verifyShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m.PlayerAvatar.waitForPlayerChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

**Additional Topics:** Entities and Components, User Interface

### gui.mods.mod_mring_xray50m._mod_mring_xray50m_on_enter_world

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_mring_xray50m._mod_mring_xray50m_on_leave_world

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_mring_xray50m.mod_mring_xray50m

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_model", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_area", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_running", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_callback_id", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_arena", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_motor", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_player_vehicle", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_visible", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_player", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

**Additional Topics:** User Interface

## Relationships

- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> ClientChat.ClientChat (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **INHERITS** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.showTracer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.tuneupVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateMultiGunCollisions (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.set_isGunLocked (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.processInvitations (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.receiveBattleResults (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.killEngine (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleGunReloadTime (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleGear (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.deviceStates (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.activateGoodie (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.projectileMover (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.setVehicleOverturned (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.initSpace (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.controlAnotherVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.targetBlur (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleAlive (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.reload (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onRandomEvent (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateGunMarker (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntArrStrArr (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.addBotToArena (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.waitForPlayerChoice (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.replenishAmmo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.addBotToArenaEx (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.logXMPPEvents (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.physicModeChanged (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._mtvm_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdStr (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__initGUI (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onSwitchViewpoint (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._m_beams_enemy_guns_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateResourceAmount (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateCarriedFlagPositions (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateDualGunStatus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.setProjectilesPause (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onKickedFromServer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onLoginToCellFailed (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.battleEventsSummary (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdNoArgs (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__doCmd (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.resetVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.teleportVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.set_observableTeamID (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._mtvm_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.beforeSetupUpdate (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onAction (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.requestAccountStats (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.handleKey (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.logBattleLoadingFinished (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt3Str (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onBecomePlayer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.leaveArena (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.showVehicleDamageInfo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.set_playerVehicleID (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.shootDualGun (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.selectPlayer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt4 (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt3 (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt2Str (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateQuestProgress (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateTargetVehicleID (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.enemySPGShotSound (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.syncVehicleAttrs (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._m_beams_enemy_guns_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.setComponentsVisibility (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onUnitCallOk (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onIGRTypeChanged (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.cancelChargeCB (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.makeDenunciation (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleSettings (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.shoot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onTokenReceived (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isVehiclesColorized (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.reloadPlans (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._vegcam_original_leave (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onAutoAimVehicleLost (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.enableServerAim (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.cancelWaitingForShot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.handleKeyEvent (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.initCompleted (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.loadPrerequisites (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateOverturnLevel (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateTargetingInfo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateDualGunState (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isWaitingForShot (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onObservedByEnemy (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startGUI (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.storeClientCtx (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.canMakeDualShot (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleMoving (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isDisableRespawnMode (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onCmdResponse (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateSiegeStateStatus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleAmmoStates (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.prerequisites (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onUnitError (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.vehicle_onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isObserver (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.showDevelopmentInfo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onCollisionWithVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.muteSounds (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onKickedFromArena (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleOverturned (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.magneticAutoAimTags (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleSpeeds (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.dropStopUntilFireMode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntStr (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.requestToken (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.tuneupVehiclePhysics (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerEnemySpotted (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onBecomeNonPlayer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onPrereqsLoaded (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isOwnBarrelUnderWater (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.flGetAbilitiesProperties (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.showVehicleError (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerVehicleDetected (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.receiveNotification (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.getVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.verifyShooting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onRankUpdated (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onRoundFinished (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.stopSetupSelection (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.consistentMatrices (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.userSeesWorld (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt2 (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleDestroyTimer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.setForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isSimulationSceneActive (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.moveVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.change_rank_xp (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleHealth (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.setPlayerReadyToBattle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.enemySPGHit (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.receiveEmptyBattleResults (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.getVehicleAttached (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onSpaceLoaded (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleMatrix (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.modifyPlayerRelations (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.playSoundIfNotMuted (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateBurnoutUnavailable (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onLockTarget (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.showOwnVehicleHitDirection (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.addOrRemoveMarkerTo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerInSectorChanged (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateDrownLevel (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onEnterWorld (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onDynamicComponentCreated (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.vehicle_onAppearanceReady (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.autoAimVehicle (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.followTeamID (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleClipReloadTime (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.stopTracer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.inCharge (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.cancelShootingCB (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.targetFocus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._vegcam_original_enter (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehiclePosition (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.fireInVehicle (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.explodeProjectile (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.autoAim (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.target (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.hotReloadCGF (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.showShotResults (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.receivePhysicsDebugInfo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.predictVehicleSetting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._update (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateAvatarPrivateStats (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.aimingInfo (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isSynchronized (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isOnArena (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onCmdResponseExt (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onRepairPointAction (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.hasBonusCap (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onVehicleChanged (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.setClientReady (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdStrArr (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.setIsObserver (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.banUnbanUser (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.redrawVehicleOnRespawn (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateArena (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onFrictionWithVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.update (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onBattleEvents (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.receiveAccountStats (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onStreamComplete (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.startResurrecting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntArr (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.vehicles (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isPlayerInSquad (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleDrowning (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar.updateBurnoutWarning (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reportLag (Runtime class dictionary)
- gui.mods.mod_mring_xray50m - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.mods.mod_mring_xray50m - **EXPOSES_RUNTIME_INSTANCE** -> gui.mods.mod_mring_xray50m.BattleTankCircle (Instance found in module global namespace)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._is_vehicle_alive (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._get_camera_mode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle.stop (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._tick (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._start_loop (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._on_period_change (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._create_circle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._schedule (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._update_visibility (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._read_flag (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle.attach (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._deactivate (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._get_player_vehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle - **DECLARES_METHOD** -> gui.mods.mod_mring_xray50m.BattleTankCircle._stop_loop (Runtime class dictionary)
- gui.mods.mod_mring_xray50m - **IMPORTS** -> BigWorld (Runtime module namespace reference)