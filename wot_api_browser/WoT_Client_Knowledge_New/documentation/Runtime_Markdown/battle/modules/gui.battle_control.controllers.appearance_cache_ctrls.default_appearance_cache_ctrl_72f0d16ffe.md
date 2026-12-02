# gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl
- **Objects:** 46
- **Updated:** 2026-12-02 11:03:58

## Objects

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "CGF", 
    "DefaultAppearanceCacheController", 
    "IAppearanceCache", 
    "IAppearanceCacheController", 
    "SoftException", 
    "VehicleAppearanceCacheInfo", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "iteritems", 
    "logging", 
    "wg_async"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_DefaultAppearanceCacheController__cacheVehicle", 
    "_addListeners", 
    "_appearanceCache", 
    "_cacheAllVehicles", 
    "_cachePlayerGroupVehicles", 
    "_onPlayerGroupsUpdated", 
    "_precache", 
    "_removeListeners", 
    "_setCacheAppearanceFunc", 
    "addVehicleInfo", 
    "arenaLoadCompleted", 
    "getAppearance", 
    "getControllerID", 
    "invalidateVehiclesInfo", 
    "reloadAppearance", 
    "startControl", 
    "stopControl", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAppearanceCacheController"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._precache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "getAppearance", 
    "loadResources", 
    "removeAppearance", 
    "stopLoading", 
    "unloadResources"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.getAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.loadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.removeAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.stopLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.unloadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAppearance", 
    "reloadAppearance"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController.getAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController.reloadAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleAppearanceCacheInfo(typeDescr, health, isCrewActive, isTurretDetached, outfitCD, forceDynAttachmentLoading, entityGameObject, respawnID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entityGameObject", 
    "forceDynAttachmentLoading", 
    "health", 
    "isCrewActive", 
    "isTurretDetached", 
    "outfitCD", 
    "respawnID", 
    "typeDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Vehicles, BigWorld Engine, Crew and Skills

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleAppearanceCacheInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleAppearanceCacheInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.entityGameObject

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Entities and Components, Vehicles, BigWorld Engine, Vehicle Customization

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.forceDynAttachmentLoading

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.health

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization, Damage and Destruction, Entities and Components

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.isCrewActive

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Crew and Skills, Vehicle Customization, Entities and Components

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.outfitCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.respawnID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl._logger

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

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController.getAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._precache (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.outfitCD (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._make (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.typeDescr (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._replace (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.entityGameObject (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._asdict (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.forceDynAttachmentLoading (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.respawnID (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.health (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.isTurretDetached (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.isCrewActive (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.unloadResources (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.loadResources (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.stopLoading (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.clear (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.removeAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache - **DECLARES_METHOD** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.getAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)