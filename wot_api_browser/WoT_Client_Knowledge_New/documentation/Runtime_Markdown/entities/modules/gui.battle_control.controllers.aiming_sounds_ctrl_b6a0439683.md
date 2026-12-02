# gui.battle_control.controllers.aiming_sounds_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.aiming_sounds_ctrl
- **Objects:** 52
- **Updated:** 2026-12-02 11:03:58

## Objects

### gui.battle_control.controllers.aiming_sounds_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/aiming_sounds_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AimingSoundsCtrl", 
    "BATTLE_CTRL_ID", 
    "IAimingSoundsCtrl", 
    "IBattleSessionProvider", 
    "_AIMING_SOUND", 
    "_DUAL_ACC_SOUND", 
    "_EMPTY_SOUND", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "division", 
    "typing"
  ]
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AimingSoundsCtrl__playSoundNotification", 
    "_AimingSoundsCtrl__sessionProvider", 
    "_AimingSoundsCtrl__setAimingEnded", 
    "_AimingSoundsCtrl__setDualAimingEnded", 
    "_AimingSoundsCtrl__updateDispersion", 
    "getControllerID", 
    "updateDispersion"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl"
  ]
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__playSoundNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__setAimingEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__setDualAimingEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__updateDispersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, multFactor, aimingFactor, idealFactor, aimingSetter, notification, skipNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl.updateDispersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotFactor, multFactor, aimingFactor, idealFactor, dualAccMultFactor, dualAccFactor, idealDualAccFactor, hasDualAcc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "startControl", 
    "stopControl", 
    "updateDispersion"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.updateDispersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotFactor, multFactor, aimingFactor, idealFactor, dualAccMultFactor, dualAccFactor, idealDualAccFactor, hasDualAcc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider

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

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Aiming and Accuracy, Sound and Audio, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Damage and Destruction

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Aiming and Accuracy, Sound and Audio, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Aiming and Accuracy, Sound and Audio, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Aiming and Accuracy, Sound and Audio, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Client-Server Communication

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Damage and Destruction

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Visual Effects

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Ballistics and Shells, Battle Logic

### gui.battle_control.controllers.aiming_sounds_ctrl._AIMING_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sight_convergence

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl._DUAL_ACC_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dual_aiming

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.aiming_sounds_ctrl._EMPTY_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.aiming_sounds_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl - **INHERITS** -> gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl (Runtime class __bases__)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__setAimingEnded (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl.updateDispersion (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__playSoundNotification (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__updateDispersion (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__setDualAimingEnded (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.aiming_sounds_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.aiming_sounds_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.startControl (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.updateDispersion (Runtime class dictionary)