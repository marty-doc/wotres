# gui.battle_control.controllers.map_zones_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.map_zones_ctrl
- **Objects:** 78
- **Updated:** 2026-12-02 11:04:08

## Objects

### gui.battle_control.controllers.map_zones_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/map_zones_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DestroyTimerViewState", 
    "Event", 
    "IBattleSessionProvider", 
    "IMapZonesController", 
    "MapZonesController", 
    "RandomEventZoneUINotificationType", 
    "SoundGroups", 
    "SoundNotifications", 
    "TIMER_VIEW_STATE", 
    "VEHICLE_VIEW_STATE", 
    "WeatherZoneUINotificationType", 
    "_randomEventsNotificationMapping", 
    "_weatherNotificationMapping", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "code", 
    "level", 
    "makeCloseAllState", 
    "makeCloseTimerState", 
    "needToCloseAll", 
    "needToCloseTimer", 
    "needToShow", 
    "startTime", 
    "totalTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.makeCloseAllState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState"
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.makeCloseTimerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState"
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToCloseAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState"
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToCloseTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState"
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState"
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "addMarkerToZone", 
    "addTransformedZone", 
    "enterRandomEventZone", 
    "enterWeatherZone", 
    "exitRandomEventZone", 
    "exitWeatherZone", 
    "getTransformedZones", 
    "getZoneMarkers", 
    "onMarkerFromZoneRemoved", 
    "onMarkerProgressUpdated", 
    "onMarkerToZoneAdded", 
    "onTransformedZoneRemoved", 
    "onZoneTransformed", 
    "removeMarkerFromZone", 
    "removeRandomEventZone", 
    "removeTransformedZone", 
    "removeWeatherZone"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.addMarkerToZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarkerAccess, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.addTransformedZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.enterRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.enterWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.exitRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.exitWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.getTransformedZones

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.getZoneMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeMarkerFromZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeTransformedZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "addMarkerToZone", 
    "addTransformedZone", 
    "enterRandomEventZone", 
    "enterWeatherZone", 
    "exitRandomEventZone", 
    "exitWeatherZone", 
    "getControllerID", 
    "getTransformedZones", 
    "getZoneMarkers", 
    "removeMarkerFromZone", 
    "removeRandomEventZone", 
    "removeTransformedZone", 
    "removeWeatherZone", 
    "sessionProvider", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IMapZonesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.addMarkerToZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarkerAccess, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.addTransformedZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.enterRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.enterWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.exitRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.exitWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getTransformedZones

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getZoneMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeMarkerFromZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeTransformedZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.RandomEventZoneUINotificationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DANGER_ZONE", 
    "MAP_DEATH_ZONE", 
    "WARNING_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.map_zones_ctrl.SoundNotifications

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DANGER_ZONE_ENTER", 
    "DANGER_ZONE_EXIT", 
    "DANGER_ZONE_MARKER_START", 
    "DANGER_ZONE_MARKER_STOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.map_zones_ctrl.TIMER_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Maps and Environment

### gui.battle_control.controllers.map_zones_ctrl.WeatherZoneUINotificationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BLIZZARD_ZONE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "RAIN_ZONE", 
    "SANDSTORM_ZONE", 
    "SMOKE_ZONE", 
    "TORNADO_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

## Relationships

- gui.battle_control.controllers.map_zones_ctrl.SoundNotifications - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.WeatherZoneUINotificationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.map_zones_ctrl.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToCloseAll (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.makeCloseTimerState (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToCloseTimer (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.makeCloseAllState (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToShow (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.enterWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeTransformedZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeMarkerFromZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.getZoneMarkers (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.enterRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.exitRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.addMarkerToZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.exitWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.getTransformedZones (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.addTransformedZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.TIMER_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.RandomEventZoneUINotificationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.battle_control.controllers.map_zones_ctrl - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IMapZonesController (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.enterWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeTransformedZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeMarkerFromZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getZoneMarkers (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.addMarkerToZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.enterRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.exitWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getTransformedZones (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.exitRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController - **DECLARES_METHOD** -> gui.battle_control.controllers.map_zones_ctrl.MapZonesController.addTransformedZone (Runtime class dictionary)