# frontline.gui.prb_control.entities.epic_battle_training.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/frontline.gui.prb_control.entities.epic_battle_training.ctx
- **Objects:** 31
- **Updated:** 2026-12-02 10:59:18

## Objects

### frontline.gui.prb_control.entities.epic_battle_training.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "EpicTrainingSettingsCtx", 
    "JoinEpicBattleTrainingCtx", 
    "JoinLegacyCtx", 
    "PREBATTLE_TYPE", 
    "ReprInjector", 
    "TeamSettingsCtx", 
    "_FUNCTIONAL_FLAG", 
    "_REQUEST_TYPE", 
    "absolute_import", 
    "prb_settings"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_EpicTrainingSettingsCtx__arenaTypeID", 
    "_EpicTrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.areSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.fetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.getArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.getRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.isArenaTypeIDChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.isRoundLenChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.setArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.setRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roundLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinEpicBattleTrainingCtx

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getPrbClusterId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.PREBATTLE_TYPE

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.areSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isCommentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isOpenedChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.setComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.setOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic_battle_training.ctx._FUNCTIONAL_FLAG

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic_battle_training.ctx._REQUEST_TYPE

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

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- frontline.gui.prb_control.entities.epic_battle_training.ctx - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic_battle_training.ctx._REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx._FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector.simple (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector.withParent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isOpened (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.areSettingsChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isCommentChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.setOpened (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.setComment (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.getRequestType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.getComment (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isOpenedChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getRequestType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getBonusType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getPrbClusterId (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinEpicBattleTrainingCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.fetch (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.setRoundLen (Runtime class dictionary)