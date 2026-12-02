# gui.battle_control.controllers.view_points_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.view_points_ctrl
- **Objects:** 37
- **Updated:** 2026-12-02 11:04:17

## Objects

### gui.battle_control.controllers.view_points_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/view_points_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AliveItemsCollection", 
    "AllyItemsCollection", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "IViewPointsController", 
    "LOG_DEBUG", 
    "RankedVehicleInfoSortKey", 
    "SpawnGroupVehicleInfoSortKey", 
    "SquadmanSpawnGroupVehicleInfoSortKey", 
    "SquadmanVehicleInfoSortKey", 
    "VehicleInfoSortKey", 
    "VehiclesItemsCollection", 
    "ViewPointsController", 
    "absolute_import", 
    "functools", 
    "weakref"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildSeq", 
    "_collection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection._buildSeq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildSeq"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection._buildSeq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.IViewPointsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtrlScope", 
    "updateAttachedVehicle", 
    "updateViewPoints"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.IViewPointsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.IViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.IViewPointsController.updateAttachedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.IViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.view_points_ctrl.IViewPointsController.updateViewPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.IViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

**Additional Topics:** User Interface, Vehicles, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey"
}

**Additional Topics:** User Interface, Vehicles, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "prebattleID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey"
  ]
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "prebattleID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_cmp", 
    "vInfoVO", 
    "vStatsVO"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildSeq", 
    "_getID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections._Collection"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection._buildSeq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection._getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_ViewPointsController__arenaDP", 
    "_ViewPointsController__currentVehicleID", 
    "_ViewPointsController__currentViewPointID", 
    "_ViewPointsController__defineSortKeys", 
    "_ViewPointsController__doSelect", 
    "_ViewPointsController__doSwitch", 
    "_ViewPointsController__normalSortKey", 
    "_ViewPointsController__points", 
    "_ViewPointsController__squadManSortKey", 
    "getControllerID", 
    "selectVehicle", 
    "selectViewPoint", 
    "startControl", 
    "stopControl", 
    "switch", 
    "unselectVehicle", 
    "updateAttachedVehicle", 
    "updateViewPoints"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IViewPointsController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__defineSortKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__doSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isViewpoint, vehOrPointId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__doSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, switchToNext, items, currentItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.selectViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.switch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.unselectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.updateAttachedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.controllers.view_points_ctrl.ViewPointsController.updateViewPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.view_points_ctrl.ViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.RankedVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IViewPointsController (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController.updateViewPoints (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController.unselectVehicle (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController.selectVehicle (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__doSelect (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__doSwitch (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController.switch (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController.updateAttachedVehicle (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController.selectViewPoint (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController._ViewPointsController__defineSortKeys (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.ViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.ViewPointsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.AliveItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl - **IMPORTS** -> functools (Runtime module namespace reference)
- gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.SpawnGroupVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection - **INHERITS** -> gui.battle_control.arena_info.vos_collections._Collection (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection._getID (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.VehiclesItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.SquadmanVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.IViewPointsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.IViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.IViewPointsController.updateViewPoints (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.IViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.IViewPointsController.updateAttachedVehicle (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.IViewPointsController - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.IViewPointsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.SquadmanSpawnGroupVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.AllyItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.controllers.view_points_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey - **DECLARES_METHOD** -> gui.battle_control.controllers.view_points_ctrl.VehicleInfoSortKey._cmp (Runtime class dictionary)