# battle_royale.cgf_components.loot_transparency

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/battle_royale.cgf_components.loot_transparency
- **Objects:** 296
- **Updated:** 2026-12-02 10:57:32

## Objects

### battle_royale.cgf_components.loot_transparency

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/cgf_components/loot_transparency.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CGF", 
    "CTRL_MODES", 
    "CTRL_MODE_NAME", 
    "ComponentProperty", 
    "GenericComponents", 
    "IS_CLIENT", 
    "LootSensorComponent", 
    "LootSensorSystem", 
    "LootTransparencyTriggerComponent", 
    "Math", 
    "PlayerAvatar", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.CTRL_MODE_NAME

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

### battle_royale.cgf_components.loot_transparency.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.ComponentProperty"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.ComponentProperty"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.ComponentProperty"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.ComponentProperty"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.ComponentProperty"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.LootSensorComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.LootSensorSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AreaTriggerAccess", 
    "AvatarActivated", 
    "DynamicModelAccess", 
    "LootSensorActivated", 
    "LootSensorDeactivated", 
    "ParticleAccess", 
    "Reactions", 
    "TransparencyTriggerAccess", 
    "_LOOT_SENSOR_PREFAB", 
    "_LootSensorSystem__changeModelMaterial", 
    "_LootSensorSystem__changeParticleProperies", 
    "_LootSensorSystem__onEnter", 
    "_LootSensorSystem__onExit", 
    "_SENSOR_CTRL_MODES", 
    "onAdded", 
    "onAvatarAdded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__changeModelMaterial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, materialName, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__changeParticleProperies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, particle, opacity, emissionRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, who, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, who, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.loot_transparency.LootSensorSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootSensor, triggerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.loot_transparency.LootSensorSystem.onAvatarAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.loot_transparency.LootSensorSystem.onRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootSensor, triggerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.loot_transparency.LootSensorSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.loot_transparency.LootTransparencyTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "alphaColor", 
    "alphaEmissionRate", 
    "alphaOpacity", 
    "baseColor", 
    "baseEmissionRate", 
    "baseOpacity", 
    "domain", 
    "editorTitle", 
    "group", 
    "model", 
    "modelMaterial", 
    "particles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__clearTimedOutShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, callback, waitCallsLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Camera and View, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__destroyGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__doCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doCmdMethod, cmd, callback, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, enableAiming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__dumpVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getLeftTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, isFocused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__gunDamagedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__initGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__initGunRotator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__makeScreenShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onInitStepCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onTimedOutCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__processVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__processVehicleEquipments

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Platform and System Integration

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reloadGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reportClientStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reportLag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__setIsOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onArena)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__showTimedOutShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startWaitingForCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__tryChargeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chargeActionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__tryShootCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__verifyShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, resetControllers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt2Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt3Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt4

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, int4, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, arr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntArrStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, intArr, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdNoArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._m_beams_enemy_guns_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._m_beams_enemy_guns_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mautorepair_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mautorepair_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mod_mring_xray50m_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mod_mring_xray50m_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mtvm_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mtvm_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._vegcam_original_enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._vegcam_original_leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.activateGoodie

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.addBotToArena

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.addBotToArenaEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleTypeName, team, *moduleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.addOrRemoveMarkerTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.aimingInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.autoAim

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.autoAimVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.banUnbanUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.battleEventsSummary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, summary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.beforeSetupUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.canMakeDualShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelChargeCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelShootingCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.change_rank_xp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.consistentMatrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.controlAnotherVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.deviceStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.dropStopUntilFireMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.enableOwnVehicleAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.enableServerAim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.enemySPGHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.enemySPGShotSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shooterPosition, targetPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.explodeProjectile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.fireInVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.flGetAbilitiesProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.followTeamID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getAttachedVehicleTurretMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getForcedGuiControlModeFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleHullAimingPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehiclePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleShotDispersionAngle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleSpeeds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleStabilisedMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getVehicleAttached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleVehicleCollidedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehA, vehB, hitPt, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.hasBonusCap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.hotReloadCGF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.inCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.initCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.initSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isDisableRespawnMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isOnArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isOwnBarrelUnderWater

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isPlayerInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isSimulationSceneActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isSynchronized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleDrowning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleOverturned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehiclesColorized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isWaitingForShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.killEngine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.leaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.loadPrerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.logBattleLoadingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.logXMPPEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intArr, strArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.magneticAutoAimTags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeDefaultAvatarShotParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeDenunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, violatorKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeVehicleMovementCommandByKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.messenger_onActionByServer_chat2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.modifyPlayerRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVehicleID, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.moveVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.moveVehicleByCurrentKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.muteSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMuteSounds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onAutoAimVehicleLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lossReasonFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBattleEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCmdResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCmdResponseExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCollisionWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, energy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onFrictionWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherID, frictionPoint, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onIGRTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reasonCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLockTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, playVoiceNotifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLoginToCellFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onObservedByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, detectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onPrereqsLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resNames, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRandomEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRankUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRepairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winnerTeam, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerEnemySpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerInSectorChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isScanning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerVehicleDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSpaceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onStreamComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, streamID, desc, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onUnitCallOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onUnitError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.physicModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.playSoundIfNotMuted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.predictVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, code, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.processInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.projectileMover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveEmptyBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _isSuccess, _data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.receivePhysicsDebugInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.redrawVehicleOnRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.reloadPlans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.replenishAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.requestAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.requestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.resetVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setClientReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setComponentsVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setIsObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setPlayerReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setProjectilesPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setUpdatedGoodiesSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updatedSnapshot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setVehicleOverturned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOverturned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_isGunLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_observableTeamID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleAuxPhysicsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleGear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleHullAimingPitchPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_playerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.shoot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.shootDualGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showDevelopmentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, arg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showOtherVehicleDamagedDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showOwnVehicleHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showShotResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showVehicleDamageInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showVehicleError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.startResurrecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.startWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.stopSetupSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.stopTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.storeClientCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.syncVehicleAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.targetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.targetFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.teleportVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.tuneupVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.tuneupVehiclePhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pickledDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateBurnoutUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateBurnoutWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateCarriedFlagPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagIDs, positions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDeathZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDestroyedDevicesIsRepairing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDrownLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, level, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDualGunState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDualGunStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateMultiGunCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateOverturnLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, level, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updatePersonalDeathZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, strikeDelay, launchTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, progressesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateResourceAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourcePointID, newAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateSiegeStateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateTargetVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateTargetingInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleClipReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleDeathZoneTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleDestroyTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleOptionalDeviceStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, deviceID, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, code, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.userSeesWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicle_onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicle_onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.verifyShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.waitForPlayerChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.cgf_components.loot_transparency.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> ClientChat.ClientChat (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **INHERITS** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.showTracer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.tuneupVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateMultiGunCollisions (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_isGunLocked (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.processInvitations (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveBattleResults (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.killEngine (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleGunReloadTime (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleGear (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.deviceStates (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.activateGoodie (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.projectileMover (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.setVehicleOverturned (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.initSpace (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.controlAnotherVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.targetBlur (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleAlive (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.reload (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRandomEvent (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateGunMarker (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntArrStrArr (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.addBotToArena (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.waitForPlayerChoice (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.replenishAmmo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.addBotToArenaEx (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.logXMPPEvents (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.physicModeChanged (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._mtvm_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdStr (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__initGUI (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSwitchViewpoint (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._m_beams_enemy_guns_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateResourceAmount (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateCarriedFlagPositions (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDualGunStatus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.setProjectilesPause (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onKickedFromServer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLoginToCellFailed (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.battleEventsSummary (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdNoArgs (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__doCmd (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.resetVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.teleportVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_observableTeamID (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._mtvm_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.beforeSetupUpdate (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onAction (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.requestAccountStats (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleKey (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.logBattleLoadingFinished (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt3Str (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBecomePlayer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.leaveArena (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.showVehicleDamageInfo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_playerVehicleID (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.shootDualGun (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.selectPlayer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt4 (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt3 (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt2Str (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateQuestProgress (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateTargetVehicleID (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.enemySPGShotSound (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.syncVehicleAttrs (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._m_beams_enemy_guns_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.setComponentsVisibility (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onUnitCallOk (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onIGRTypeChanged (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelChargeCB (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeDenunciation (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleSettings (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.shoot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onTokenReceived (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehiclesColorized (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.reloadPlans (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._vegcam_original_leave (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onAutoAimVehicleLost (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.enableServerAim (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleKeyEvent (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.initCompleted (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.loadPrerequisites (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateOverturnLevel (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateTargetingInfo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDualGunState (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isWaitingForShot (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onObservedByEnemy (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startGUI (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.storeClientCtx (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.canMakeDualShot (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleMoving (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isDisableRespawnMode (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCmdResponse (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateSiegeStateStatus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleAmmoStates (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.prerequisites (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onUnitError (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicle_onLeaveWorld (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isObserver (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.showDevelopmentInfo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCollisionWithVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.muteSounds (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onKickedFromArena (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleOverturned (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.magneticAutoAimTags (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleSpeeds (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.dropStopUntilFireMode (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntStr (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.requestToken (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.tuneupVehiclePhysics (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerEnemySpotted (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBecomeNonPlayer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onPrereqsLoaded (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isOwnBarrelUnderWater (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.flGetAbilitiesProperties (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.showVehicleError (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerVehicleDetected (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveNotification (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.getVehicleDescriptor (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.verifyShooting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRankUpdated (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRoundFinished (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.stopSetupSelection (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.consistentMatrices (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.userSeesWorld (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt2 (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleDestroyTimer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.setForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isSimulationSceneActive (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.moveVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.change_rank_xp (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleHealth (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.setPlayerReadyToBattle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.enemySPGHit (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveEmptyBattleResults (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.getVehicleAttached (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSpaceLoaded (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleMatrix (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.modifyPlayerRelations (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.playSoundIfNotMuted (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateBurnoutUnavailable (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLockTarget (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.showOwnVehicleHitDirection (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.addOrRemoveMarkerTo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerInSectorChanged (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDrownLevel (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onEnterWorld (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onDynamicComponentCreated (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicle_onAppearanceReady (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.autoAimVehicle (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.followTeamID (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleClipReloadTime (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.stopTracer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.inCharge (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelShootingCB (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.targetFocus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._vegcam_original_enter (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehiclePosition (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.fireInVehicle (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.explodeProjectile (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.autoAim (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.target (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.hotReloadCGF (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.showShotResults (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.receivePhysicsDebugInfo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.predictVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._update (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.aimingInfo (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isSynchronized (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isOnArena (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCmdResponseExt (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRepairPointAction (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.hasBonusCap (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onVehicleChanged (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.setClientReady (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdStrArr (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.setIsObserver (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.banUnbanUser (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.redrawVehicleOnRespawn (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateArena (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.startWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onFrictionWithVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.update (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBattleEvents (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveAccountStats (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onStreamComplete (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.startResurrecting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntArr (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicles (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isPlayerInSquad (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleDrowning (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLeaveWorld (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateBurnoutWarning (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reportLag (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency - **IMPORTS** -> Triggers (Runtime module namespace reference)
- battle_royale.cgf_components.loot_transparency.LootTransparencyTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.ComponentProperty.index (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.ComponentProperty.name (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.ComponentProperty - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.cgf_components.loot_transparency.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.LootSensorComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.LootSensorSystem.update (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__changeParticleProperies (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.LootSensorSystem.onAvatarAdded (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__onExit (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.LootSensorSystem.onRemoved (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__onEnter (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__changeModelMaterial (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem - **DECLARES_METHOD** -> battle_royale.cgf_components.loot_transparency.LootSensorSystem.onAdded (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- battle_royale.cgf_components.loot_transparency - **IMPORTS** -> CGF (Runtime module namespace reference)
- battle_royale.cgf_components.loot_transparency - **IMPORTS** -> Math (Runtime module namespace reference)