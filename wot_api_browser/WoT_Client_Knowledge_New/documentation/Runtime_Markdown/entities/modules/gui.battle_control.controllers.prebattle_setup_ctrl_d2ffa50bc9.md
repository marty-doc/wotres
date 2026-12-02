# gui.battle_control.controllers.prebattle_setup_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.prebattle_setup_ctrl
- **Objects:** 114
- **Updated:** 2026-12-02 11:04:11

## Objects

### gui.battle_control.controllers.prebattle_setup_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/prebattle_setup_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "Event", 
    "EventManager", 
    "GenericComponents", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "IPrebattleSetupController", 
    "Math", 
    "PrebattleSetupController", 
    "Sounds", 
    "TankSetups", 
    "VehicleBuilder", 
    "_SceneController", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "constants", 
    "dependency", 
    "iteritems", 
    "logging", 
    "playSound", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.ARENA_PERIOD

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.Event"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.EventManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.EventManager"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.EventManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "chooseVehicle", 
    "confirmVehicleSelection", 
    "getCtrlScope", 
    "getCurrentGUIVehicle", 
    "getCurrentVehicleInfo", 
    "getVehiclesList", 
    "isSelectionConfirmed", 
    "isVehicleStateIndicatorAllowed", 
    "onBattleStarted", 
    "onSelectionConfirmed", 
    "onTeammateSelectionStatuses", 
    "onVehicleChanged", 
    "onVehiclesListUpdated", 
    "setAvailableVehicles", 
    "switchPrebattleSetup", 
    "updateConfirmationStatuses", 
    "updateSpawnPoints", 
    "updateVehicleInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.chooseVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.confirmVehicleSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCurrentGUIVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCurrentVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.isSelectionConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.isVehicleStateIndicatorAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.setAvailableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.switchPrebattleSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateConfirmationStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_PrebattleSetupController__extendWithDataFromList", 
    "_PrebattleSetupController__makeGUIVehicle", 
    "_PrebattleSetupController__sessionProvider", 
    "_PrebattleSetupController__updatePeriod", 
    "_updatePreBattleSetup", 
    "chooseVehicle", 
    "confirmVehicleSelection", 
    "getControllerID", 
    "getCurrentGUIVehicle", 
    "getCurrentVehicleInfo", 
    "getVehicleHealth", 
    "getVehiclesList", 
    "invalidatePeriodInfo", 
    "isSelectionConfirmed", 
    "isVehicleStateIndicatorAllowed", 
    "setAvailableVehicles", 
    "setPeriodInfo", 
    "startControl", 
    "stopControl", 
    "switchPrebattleSetup", 
    "updateConfirmationStatuses", 
    "updateSpawnPoints", 
    "updateVehicleInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__extendWithDataFromList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__makeGUIVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__updatePeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._updatePreBattleSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.chooseVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.confirmVehicleSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getCurrentGUIVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getCurrentVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.isSelectionConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.isVehicleStateIndicatorAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.setAvailableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.switchPrebattleSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateConfirmationStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.Sounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "ENTER", 
    "ENTER_ELITE_VIEW", 
    "GAMEPLAY_SETUP_SWITCH", 
    "MODIFICATION_DESTROY", 
    "MODIFICATION_MOUNT", 
    "SETUP_SWITCH", 
    "STATE_PLACE", 
    "STATE_PLACE_PP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.TankSetups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleBuilder__assertNotSet", 
    "_VehicleBuilder__getUnpackedPostProgressionActionCDs", 
    "_VehicleBuilder__itemsFactory", 
    "_VehicleBuilder__setExtData", 
    "_VehicleBuilder__setInvData", 
    "_VehicleBuilder__updateInvData", 
    "getResult", 
    "setAmmunitionSetups", 
    "setCrew", 
    "setModifiers", 
    "setPostProgressionState", 
    "setRoleSlot", 
    "setSettings", 
    "setShells", 
    "setStrCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__assertNotSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (target, keys)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__setExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__setInvData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__updateInvData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.getResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setAmmunitionSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehSetups, setupIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setPostProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehPostProgression, disabledSwitchGroupIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setRoleSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, strCD, vehSetups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setStrCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, strCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SceneController__createSpawnPointPrefab", 
    "_SceneController__dynObjectsCache", 
    "_SceneController__getAreaColor", 
    "_SceneController__onVehicleEnterWorld", 
    "clear", 
    "createSpawnPoint", 
    "updateSpawnPoint"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__createSpawnPointPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, positionNumber, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__getAreaColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__onVehicleEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.createSpawnPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, positionNumber, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.updateSpawnPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.prebattle_setup_ctrl.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_setup_ctrl.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.prebattle_setup_ctrl - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_setup_ctrl.TankSetups - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__getAreaColor (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__onVehicleEnterWorld (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.createSpawnPoint (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__createSpawnPointPrefab (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.updateSpawnPoint (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.EventManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.hasAnyListener (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.register (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setModifiers (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setShells (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setAmmunitionSetups (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__setInvData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setPostProgressionState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setRoleSlot (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.getResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__updateInvData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__assertNotSet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setStrCD (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__setExtData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.isVehicleStateIndicatorAllowed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCurrentGUIVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateConfirmationStatuses (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.setAvailableVehicles (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCurrentVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getVehiclesList (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.isSelectionConfirmed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.confirmVehicleSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateSpawnPoints (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.chooseVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.switchPrebattleSetup (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.Sounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.isVehicleStateIndicatorAllowed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__extendWithDataFromList (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._updatePreBattleSetup (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__updatePeriod (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getCurrentGUIVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateConfirmationStatuses (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__makeGUIVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.setAvailableVehicles (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getCurrentVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getVehiclesList (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.isSelectionConfirmed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.confirmVehicleSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateSpawnPoints (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.chooseVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.switchPrebattleSetup (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.Event - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_setup_ctrl.Event.clear (Runtime class dictionary)