# gui.mods.mod_m_auto_repair

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.mods.mod_m_auto_repair
- **Objects:** 338
- **Updated:** 2026-12-02 11:14:39

## Objects

### gui.mods.mod_m_auto_repair

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mods/mod_m_auto_repair.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AutoTrackRepair", 
    "BigWorld", 
    "CHECK_INTERVAL", 
    "DAMAGED_MODULE_STATES", 
    "EXTINGUISHER_TAG", 
    "IBattleSessionProvider", 
    "MANUAL_EXTINGUISHER_ID", 
    "PlayerAvatar", 
    "REPAIR_EQUIPMENT_IDS", 
    "REPAIR_TAG", 
    "TRACK_STATES", 
    "WAIT_INTERVAL", 
    "_mautorepair_on_enter_world", 
    "_mautorepair_on_leave_world", 
    "auto_repair_mod", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.mods.mod_m_auto_repair.AutoTrackRepair

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_find_equipment_keys", 
    "_fire_state", 
    "_get_controller", 
    "_get_damaged_modules", 
    "_get_player_vehicle", 
    "_is_on_arena", 
    "_read_flag", 
    "_scan_equipment", 
    "_schedule", 
    "_stop_monitoring", 
    "_tick", 
    "_try_extinguish", 
    "_try_repair", 
    "_use_equipment", 
    "reset", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._find_equipment_keys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._fire_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._get_controller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._get_damaged_modules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._get_player_vehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._is_on_arena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._read_flag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (obj, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._scan_equipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._schedule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._stop_monitoring

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._try_extinguish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._try_repair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair._use_equipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (player, controller, keys)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.AutoTrackRepair.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.CHECK_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### gui.mods.mod_m_auto_repair.EXTINGUISHER_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

extinguisher

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.MANUAL_EXTINGUISHER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__clearTimedOutShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, callback, waitCallsLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__destroyGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doCmdMethod, cmd, callback, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, enableAiming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__dumpVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Python API and Object Model

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getLeftTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, isFocused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__gunDamagedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGunRotator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Turrets and Guns

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__makeScreenShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onInitStepCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState, timeToNextState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onTimedOutCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleEquipments

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Platform and System Integration, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reloadGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportClientStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportLag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__setIsOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onArena)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showTimedOutShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForCharge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryChargeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chargeActionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryShootCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__verifyShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, resetControllers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3Str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt4

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, int2, int3, int4, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, arr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArrStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, intArr, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, int1, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdNoArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, s, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStrArr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, strArr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._m_beams_enemy_guns_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._m_beams_enemy_guns_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_enter_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_leave_world

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.activateGoodie

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArena

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArenaEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleTypeName, team, *moduleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.addOrRemoveMarkerTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_auto_repair.PlayerAvatar.aimingInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.autoAim

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.autoAimVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.banUnbanUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.battleEventsSummary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, summary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.mods.mod_m_auto_repair.PlayerAvatar.beforeSetupUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.canMakeDualShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.cancelChargeCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.cancelShootingCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.cancelWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.change_rank_xp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.consistentMatrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.controlAnotherVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.deviceStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.mods.mod_m_auto_repair.PlayerAvatar.dropStopUntilFireMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.enableOwnVehicleAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.enableServerAim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGShotSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shooterPosition, targetPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.explodeProjectile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.fireInVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.flGetAbilitiesProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.followTeamID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.getAttachedVehicleTurretMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Turrets and Guns, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.getForcedGuiControlModeFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleHullAimingPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehiclePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleShotDispersionAngle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleSpeeds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleStabilisedMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleAttached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Python API and Object Model

### gui.mods.mod_m_auto_repair.PlayerAvatar.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### gui.mods.mod_m_auto_repair.PlayerAvatar.handleVehicleCollidedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehA, vehB, hitPt, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.hasBonusCap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.hotReloadCGF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.inCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.initCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.initSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.isDisableRespawnMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.isForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.mods.mod_m_auto_repair.PlayerAvatar.isOnArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.isOwnBarrelUnderWater

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### gui.mods.mod_m_auto_repair.PlayerAvatar.isPlayerInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.isSimulationSceneActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.isSynchronized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleDrowning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleOverturned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehiclesColorized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.isWaitingForShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.killEngine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.leaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.loadPrerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.logBattleLoadingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.logXMPPEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intArr, strArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.mods.mod_m_auto_repair.PlayerAvatar.magneticAutoAimTags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.makeDefaultAvatarShotParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.makeDenunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, violatorKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.makeVehicleMovementCommandByKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.PlayerAvatar.messenger_onActionByServer_chat2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.modifyPlayerRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVehicleID, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicleByCurrentKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.muteSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMuteSounds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onAutoAimVehicleLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lossReasonFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.onBattleEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponseExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onCollisionWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, energy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onFrictionWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherID, frictionPoint, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.PlayerAvatar.onIGRTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reasonCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onLockTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, playVoiceNotifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onLoginToCellFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onObservedByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, detectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onPrereqsLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resNames, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRandomEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRankUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRepairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winnerTeam, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerEnemySpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerInSectorChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isScanning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerVehicleDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSpaceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onStreamComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, streamID, desc, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitCallOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.physicModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.playSoundIfNotMuted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.predictVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, code, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.processInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.mods.mod_m_auto_repair.PlayerAvatar.projectileMover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveEmptyBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _isSuccess, _data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.mods.mod_m_auto_repair.PlayerAvatar.receivePhysicsDebugInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.PlayerAvatar.redrawVehicleOnRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.reloadPlans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.replenishAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.requestAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.mods.mod_m_auto_repair.PlayerAvatar.requestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.mods.mod_m_auto_repair.PlayerAvatar.resetVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.setClientReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.setComponentsVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Detection and Visibility, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.setIsObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.mods.mod_m_auto_repair.PlayerAvatar.setPlayerReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.setProjectilesPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.setUpdatedGoodiesSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updatedSnapshot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.mods.mod_m_auto_repair.PlayerAvatar.setVehicleOverturned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOverturned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_isGunLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_observableTeamID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleAuxPhysicsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleGear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleHullAimingPitchPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_playerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.shoot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.shootDualGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.showDevelopmentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, arg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.showOtherVehicleDamagedDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, Entities and Components, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.showOwnVehicleHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.showShotResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.showTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleDamageInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.startResurrecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.startWaitingForShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.stopSetupSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.stopTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.storeClientCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.mods.mod_m_auto_repair.PlayerAvatar.syncVehicleAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.targetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.targetFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.teleportVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehiclePhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.mods.mod_m_auto_repair.PlayerAvatar.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pickledDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateCarriedFlagPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagIDs, positions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDeathZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Maps and Environment

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDestroyedDevicesIsRepairing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, Entities and Components

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDrownLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, level, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, Entities and Components, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateMultiGunCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateOverturnLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, level, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updatePersonalDeathZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, strikeDelay, launchTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Maps and Environment

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, progressesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateResourceAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourcePointID, newAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateSiegeStateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetingInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleClipReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDeathZoneTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment, Timers and Scheduling

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDestroyTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Turrets and Guns, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleOptionalDeviceStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, deviceID, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, code, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.userSeesWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.mods.mod_m_auto_repair.PlayerAvatar.verifyShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.PlayerAvatar.waitForPlayerChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.mods.mod_m_auto_repair.REPAIR_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

repairkit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.mods.mod_m_auto_repair.WAIT_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### gui.mods.mod_m_auto_repair._mautorepair_on_enter_world

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.mods.mod_m_auto_repair._mautorepair_on_leave_world

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.mods.mod_m_auto_repair.auto_repair_mod

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_battle_active", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_last_repair_signature", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_extinguisher_keys", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_running", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_vehicle", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_callback_id", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_player", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_repair_keys", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> ClientChat.ClientChat (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **INHERITS** -> avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.showTracer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateMultiGunCollisions (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.set_isGunLocked (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.processInvitations (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.receiveBattleResults (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.killEngine (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleGunReloadTime (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleGear (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.deviceStates (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.activateGoodie (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.projectileMover (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.setVehicleOverturned (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.initSpace (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.controlAnotherVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.targetBlur (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleAlive (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.reload (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onRandomEvent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateGunMarker (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArrStrArr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.waitForPlayerChoice (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.replenishAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArenaEx (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.logXMPPEvents (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.physicModeChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onSwitchViewpoint (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._m_beams_enemy_guns_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateResourceAmount (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateCarriedFlagPositions (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.setProjectilesPause (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromServer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onLoginToCellFailed (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.battleEventsSummary (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdNoArgs (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doCmd (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.resetVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.teleportVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.set_observableTeamID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.beforeSetupUpdate (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onAction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.requestAccountStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.handleKey (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.logBattleLoadingFinished (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3Str (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomePlayer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.leaveArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleDamageInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.set_playerVehicleID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.shootDualGun (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.selectPlayer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt4 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2Str (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateQuestProgress (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetVehicleID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGShotSound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.syncVehicleAttrs (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._m_beams_enemy_guns_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.setComponentsVisibility (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitCallOk (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onIGRTypeChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.cancelChargeCB (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.makeDenunciation (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSettings (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.shoot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onTokenReceived (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isVehiclesColorized (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.reloadPlans (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_leave (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onAutoAimVehicleLost (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.enableServerAim (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.cancelWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.handleKeyEvent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.initCompleted (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.loadPrerequisites (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateOverturnLevel (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetingInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunState (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isWaitingForShot (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onObservedByEnemy (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.storeClientCtx (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.canMakeDualShot (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleMoving (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isDisableRespawnMode (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponse (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateSiegeStateStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmoStates (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.prerequisites (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitError (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isObserver (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.showDevelopmentInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onCollisionWithVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.muteSounds (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleOverturned (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.magneticAutoAimTags (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleSpeeds (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.dropStopUntilFireMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntStr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.requestToken (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehiclePhysics (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerEnemySpotted (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomeNonPlayer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onPrereqsLoaded (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isOwnBarrelUnderWater (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.flGetAbilitiesProperties (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleError (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerVehicleDetected (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.receiveNotification (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.verifyShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onRankUpdated (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onRoundFinished (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.stopSetupSelection (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.consistentMatrices (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.userSeesWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDestroyTimer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.setForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isSimulationSceneActive (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.change_rank_xp (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleHealth (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.setPlayerReadyToBattle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGHit (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.receiveEmptyBattleResults (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleAttached (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onSpaceLoaded (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.modifyPlayerRelations (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.playSoundIfNotMuted (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutUnavailable (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onLockTarget (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.showOwnVehicleHitDirection (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.addOrRemoveMarkerTo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerInSectorChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateDrownLevel (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onEnterWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onDynamicComponentCreated (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onAppearanceReady (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.autoAimVehicle (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.followTeamID (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleClipReloadTime (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.stopTracer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.inCharge (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.cancelShootingCB (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.targetFocus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_enter (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehiclePosition (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.fireInVehicle (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.explodeProjectile (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.autoAim (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.target (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.hotReloadCGF (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.showShotResults (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.receivePhysicsDebugInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.predictVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._update (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateAvatarPrivateStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.aimingInfo (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isSynchronized (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isOnArena (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponseExt (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onRepairPointAction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.hasBonusCap (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onVehicleChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.setClientReady (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStrArr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.setIsObserver (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.banUnbanUser (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.redrawVehicleOnRespawn (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onFrictionWithVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.update (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onBattleEvents (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.receiveAccountStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onStreamComplete (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.startResurrecting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.vehicles (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isPlayerInSquad (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleDrowning (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutWarning (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportLag (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair.stop (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._use_equipment (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._tick (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._is_on_arena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._get_damaged_modules (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._find_equipment_keys (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair.reset (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._schedule (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._scan_equipment (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._stop_monitoring (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair.start (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._read_flag (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._try_repair (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._get_controller (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._try_extinguish (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._fire_state (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.AutoTrackRepair._get_player_vehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair - **EXPOSES_RUNTIME_INSTANCE** -> gui.mods.mod_m_auto_repair.AutoTrackRepair (Instance found in module global namespace)
- gui.mods.mod_m_auto_repair - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.start (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider - **DECLARES_METHOD** -> gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.mods.mod_m_auto_repair - **IMPORTS** -> BigWorld (Runtime module namespace reference)