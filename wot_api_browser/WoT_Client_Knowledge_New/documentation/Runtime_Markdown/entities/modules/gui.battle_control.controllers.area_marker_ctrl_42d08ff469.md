# gui.battle_control.controllers.area_marker_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.area_marker_ctrl
- **Objects:** 76
- **Updated:** 2026-12-02 11:03:58

## Objects

### gui.battle_control.controllers.area_marker_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/area_marker_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AreaMarkersController", 
    "BATTLE_CTRL_ID", 
    "BaseMarkerController", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_isMarkerActuallyVisibleImpl", 
    "_tickUpdate", 
    "getControllerID", 
    "getPluginID", 
    "isMarkerActuallyVisible", 
    "removeAllMarkers", 
    "sessionProvider", 
    "spaceLoadCompleted", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController._isMarkerActuallyVisibleImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, distanceToArea)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController._tickUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.getPluginID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.isMarkerActuallyVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.removeAllMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_UPDATE_TICK_LENGTH", 
    "_attachGUIToMarkers", 
    "_checkGlobalVisibilityForMarker", 
    "_checkInitedPlugin", 
    "_clear", 
    "_handleGUIVisibility", 
    "_tickUpdate", 
    "addMarker", 
    "allMarkers", 
    "allMarkersID", 
    "checkStartTimer", 
    "checkStopTimer", 
    "createMarker", 
    "getMarkerById", 
    "getPluginID", 
    "hideMarkers", 
    "hideMarkersById", 
    "init", 
    "isMarkerActuallyVisible", 
    "removeAllMarkers", 
    "removeMarker", 
    "setMarkerMatrix", 
    "showMarkers", 
    "showMarkersById", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._attachGUIToMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._checkGlobalVisibilityForMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._checkInitedPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._handleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._tickUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.addMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.allMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.allMarkersID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.checkStartTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.checkStopTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.createMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.getMarkerById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.getPluginID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.hideMarkers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.hideMarkersById

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.isMarkerActuallyVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.removeAllMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.removeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.showMarkers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.showMarkersById

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.area_marker_ctrl._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.area_marker_ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

## Relationships

- gui.battle_control.controllers.area_marker_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._clear (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.removeMarker (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.stop (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.setMarkerMatrix (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._attachGUIToMarkers (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._tickUpdate (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.checkStopTimer (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.hideMarkersById (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.allMarkers (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.getMarkerById (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.getPluginID (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.hideMarkers (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.checkStartTimer (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.removeAllMarkers (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.init (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.start (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.addMarker (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.showMarkers (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.allMarkersID (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.createMarker (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.isMarkerActuallyVisible (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._checkGlobalVisibilityForMarker (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._checkInitedPlugin (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._handleGUIVisibility (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.showMarkersById (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.area_marker_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.area_marker_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController (Runtime class __bases__)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController._tickUpdate (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.isMarkerActuallyVisible (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.getPluginID (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController._isMarkerActuallyVisibleImpl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.removeAllMarkers (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)