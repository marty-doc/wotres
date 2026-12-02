# gui.battle_control.controllers.sound_ctrls.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.sound_ctrls.common
- **Objects:** 95
- **Updated:** 2026-12-02 11:04:14

## Objects

### gui.battle_control.controllers.sound_ctrls.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/sound_ctrls/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BaseEfficiencySoundPlayer", 
    "BattleReplay", 
    "BigWorld", 
    "EquipmentComponentSoundPlayer", 
    "EventsSubscriber", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "IShotsResultSoundController", 
    "ShotsResultSoundController", 
    "SoundGroups", 
    "SoundPlayer", 
    "SoundPlayersBattleController", 
    "SoundPlayersController", 
    "VHF", 
    "VehicleStateSoundPlayer", 
    "absolute_import", 
    "dependency", 
    "isPlayerAvatar", 
    "nextTick", 
    "typing"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.BATTLE_CTRL_ID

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseEfficiencySoundPlayer__sessionProvider", 
    "_onEfficiencyReceived", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._onEfficiencyReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EquipmentComponentSoundPlayer__eventsSubscriber", 
    "_EquipmentComponentSoundPlayer__onVehicleControlling", 
    "_EquipmentComponentSoundPlayer__sessionProvider", 
    "_getComponentName", 
    "_getEquipmentName", 
    "_onEquipmentComponentUpdated", 
    "_stopSounds", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._EquipmentComponentSoundPlayer__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._getComponentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._getEquipmentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._onEquipmentComponentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentName, vehicleID, equipmentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._stopSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.addCallbackOnUnsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber"
}

**Additional Topics:** Events and Handlers

### gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.subscribeToContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate, *contextIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.subscribeToEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.unsubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getBestShotResultSound", 
    "getBestSoundEventName", 
    "getVehicleHitResultSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getBestShotResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currBest, newSoundName, otherData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getBestSoundEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bestSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getVehicleHitResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ENEMY_AND_CHASSIS_DAMAGED_BY_PROJECTILE", 
    "ENEMY_AND_GUN_DAMAGED_BY_PROJECTILE", 
    "ENEMY_DAMAGED_BY_DIRECT_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NOT_PIERCING", 
    "ENEMY_DAMAGED_BY_PROJECTILE", 
    "ENEMY_NOT_DAMAGED_AND_NOT_PIERCED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_NOT_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_RICOCHET", 
    "_ARMOR_SCREEN_FLAGS", 
    "_DEFAULT_EVENT_PREFIX", 
    "_FREQUENT_EVENT_PREFIX", 
    "_SHOT_RESULT_SOUND_PRIORITIES", 
    "_ShotsResultSoundController__invalidateCurrentVehicle", 
    "_ShotsResultSoundController__sessionProvider", 
    "getBestShotResultSound", 
    "getBestSoundEventName", 
    "getControllerID", 
    "getVehicleHitResultSound", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "skeletons.gui.sounds.IShotsResultSoundController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getBestShotResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currBest, newSoundName, otherData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getBestSoundEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bestSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getVehicleHitResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_playSound2D", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._playSound2D

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SoundPlayersBattleController__destroyPlayers", 
    "_initializeSoundPlayers", 
    "_startPlayers", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._initializeSoundPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._startPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.VHF

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ARMOR_WITH_ZERO_DF_NOT_PIERCED_BY_PROJECTILE", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_EXPLOSION", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_PROJECTILE", 
    "ATTACK_IS_COMPRESSION", 
    "ATTACK_IS_DIRECT_PROJECTILE", 
    "ATTACK_IS_EXTERNAL_EXPLOSION", 
    "ATTACK_IS_RICOCHET_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_EXPLOSION", 
    "CHASSIS_DAMAGED_BY_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_RAMMING", 
    "DEVICE_DAMAGED_BY_EXPLOSION", 
    "DEVICE_DAMAGED_BY_PROJECTILE", 
    "DEVICE_NOT_PIERCED_BY_PROJECTILE", 
    "DEVICE_PIERCED_BY_EXPLOSION", 
    "DEVICE_PIERCED_BY_PROJECTILE", 
    "FIRE_STARTED", 
    "GUN_DAMAGED_BY_EXPLOSION", 
    "GUN_DAMAGED_BY_PROJECTILE", 
    "HAS_DESTRUCTIBLE_TARGET", 
    "IS_ANY_DAMAGE_MASK", 
    "IS_ANY_IMPACT_MASK", 
    "IS_ANY_PIERCING_BY_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_DAMAGE_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_MASK", 
    "IS_SHELL_HIT_TO_VEHICLE_MASK", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_WITH_DAMAGE_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_EXPLOSION", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_PROJECTILE", 
    "RICOCHET", 
    "STUN_STARTED", 
    "VEHICLE_KILLED", 
    "VEHICLE_WAS_DEAD_BEFORE_ATTACK", 
    "_binFlagNamesByVals"
  ], 
  "bases": [
    "constants.BIN_FLAGS"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "_sessionProvider", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.common.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.common.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._playSound2D (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer.init (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.common - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.common.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.VHF - **INHERITS** -> constants.BIN_FLAGS (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController.init (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._stopSounds (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._EquipmentComponentSoundPlayer__onVehicleControlling (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._getComponentName (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer.init (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._getEquipmentName (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._onEquipmentComponentUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController - **INHERITS** -> skeletons.gui.sounds.IShotsResultSoundController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._onEfficiencyReceived (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.common - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._startPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._initializeSoundPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common - **IMPORTS** -> BigWorld (Runtime module namespace reference)