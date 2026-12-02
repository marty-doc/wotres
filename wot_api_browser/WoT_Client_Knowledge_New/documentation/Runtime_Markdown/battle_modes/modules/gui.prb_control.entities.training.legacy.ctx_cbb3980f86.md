# gui.prb_control.entities.training.legacy.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.training.legacy.ctx
- **Objects:** 54
- **Updated:** 2026-12-02 11:15:36

## Objects

### gui.prb_control.entities.training.legacy.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/training/legacy/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ChangeArenaGuiCtx", 
    "ChangeArenaVoipCtx", 
    "JoinLegacyCtx", 
    "JoinTrainingCtx", 
    "LegacyRequestCtx", 
    "OBSERVER_VEH_INVENTORY_ID", 
    "PREBATTLE_TYPE", 
    "ReprInjector", 
    "SetPlayerObserverStateCtx", 
    "SetPlayerStateCtx", 
    "TeamSettingsCtx", 
    "TrainingSettingsCtx", 
    "_FUNCTIONAL_FLAG", 
    "_REQUEST_TYPE", 
    "prb_getters", 
    "prb_settings"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChangeArenaVoipCtx__channels", 
    "getChannels", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx.getChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_JoinLegacyCtx__prbClusterId", 
    "_JoinLegacyCtx__prbID", 
    "getBonusType", 
    "getID", 
    "getPrbClusterId", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getPrbClusterId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.ctx.JoinTrainingCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getPrbTypeName"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx.getPrbTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.ctx.OBSERVER_VEH_INVENTORY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-5000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.training.legacy.ctx.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SetPlayerObserverStateCtx__isObserver", 
    "doVehicleValidation", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isObserver"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SetPlayerStateCtx__errorString", 
    "_SetPlayerStateCtx__isInitial", 
    "_SetPlayerStateCtx__isReadyState", 
    "doVehicleValidation", 
    "getLastErrorString", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isInitial", 
    "isReadyState", 
    "onResponseReceived", 
    "setErrorString", 
    "silently"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.isReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_TeamSettingsCtx__comment", 
    "_TeamSettingsCtx__isOpened", 
    "_isRequestToCreate", 
    "areSettingsChanged", 
    "getComment", 
    "getRequestType", 
    "isCommentChanged", 
    "isOpened", 
    "isOpenedChanged", 
    "setComment", 
    "setOpened"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.areSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isCommentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isOpenedChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.setComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.setOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_TrainingSettingsCtx__arenaTypeID", 
    "_TrainingSettingsCtx__isDevBattle", 
    "_TrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isDevBattle", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.areSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.fetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.getArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.getRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isArenaTypeIDChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isDevBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isRoundLenChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.setArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.setRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roundLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.training.legacy.ctx._FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.ctx._REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.prb_control.entities.training.legacy.ctx - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.ctx._REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx.getChannels (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.ctx._FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isDevBattle (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.fetch (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx.getPrbTypeName (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isOpened (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.areSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isCommentChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.setOpened (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.setComment (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.getComment (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isOpenedChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getPrbClusterId (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.isObserver (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.JoinTrainingCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx (Runtime class __bases__)