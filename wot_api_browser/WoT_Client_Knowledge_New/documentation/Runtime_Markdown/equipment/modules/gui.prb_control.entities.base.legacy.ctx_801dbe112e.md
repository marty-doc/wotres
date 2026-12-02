# gui.prb_control.entities.base.legacy.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.legacy.ctx
- **Objects:** 100
- **Updated:** 2026-12-02 11:15:07

## Objects

### gui.prb_control.entities.base.legacy.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/legacy/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AssignLegacyCtx", 
    "CTRL_ENTITY_TYPE", 
    "ChangeCommentCtx", 
    "ChangeDivisionCtx", 
    "ChangeOpenedCtx", 
    "GetLegacyRosterCtx", 
    "GroupAssignLegacyCtx", 
    "GroupSwapBetweenTeamLegacyCtx", 
    "GroupSwapInTeamLegacyCtx", 
    "JoinLegacyCtx", 
    "JoinLegacyModeCtx", 
    "KickPlayerCtx", 
    "LeaveLegacyCtx", 
    "LegacyRequestCtx", 
    "PREBATTLE_COMMENT_MAX_LENGTH", 
    "PrbCtrlRequestCtx", 
    "ReprInjector", 
    "SetPlayerStateCtx", 
    "SetTeamStateCtx", 
    "SwapTeamsCtx", 
    "TeamSettingsCtx", 
    "_CTRL_ENTITY_TYPE", 
    "_FUNCTIONAL_FLAG", 
    "_REQUEST_TYPE", 
    "g_currentVehicle", 
    "prb_getters", 
    "prb_settings", 
    "truncate_utf8"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AssignLegacyCtx__errorString", 
    "_AssignLegacyCtx__pID", 
    "_AssignLegacyCtx__roster", 
    "getLastErrorString", 
    "getPlayerID", 
    "getRequestType", 
    "getRoster", 
    "onResponseReceived", 
    "setErrorString"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.CTRL_ENTITY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChangeCommentCtx__comment", 
    "getComment", 
    "getRequestType", 
    "isCommentChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.isCommentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChangeDivisionCtx__division", 
    "getDivision", 
    "getRequestType", 
    "isDivisionChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.isDivisionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChangeOpenedCtx__isOpened", 
    "getRequestType", 
    "isOpened", 
    "isOpenedChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.isOpenedChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_GetLegacyRosterCtx__prbID", 
    "getPrbID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx.getPrbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_GroupAssignLegacyCtx__group", 
    "_GroupAssignLegacyCtx__pID", 
    "_GroupAssignLegacyCtx__roster", 
    "getGroup", 
    "getPlayerID", 
    "getRequestType", 
    "getRoster"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_GroupSwapBetweenTeamLegacyCtx__lane", 
    "getGroup", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_GroupSwapInTeamLegacyCtx__fromLane", 
    "_GroupSwapInTeamLegacyCtx__roster", 
    "_GroupSwapInTeamLegacyCtx__toLane", 
    "getGroups", 
    "getRequestType", 
    "getRoster"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx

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

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getPrbClusterId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getBonusType", 
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_KickPlayerCtx__pID", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx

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

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx.getPrbTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PREBATTLE_COMMENT_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_PrbCtrlRequestCtx__ctrlType", 
    "_PrbCtrlRequestCtx__entityID", 
    "_PrbCtrlRequestCtx__entityType", 
    "_PrbCtrlRequestCtx__flags", 
    "_PrbCtrlRequestCtx__isForced", 
    "addFlags", 
    "clearFlags", 
    "getCtrlType", 
    "getCtrlTypeName", 
    "getEnityID", 
    "getEntityType", 
    "getFlags", 
    "getFlagsToStrings", 
    "hasFlags", 
    "isForced", 
    "removeFlags", 
    "setForced"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.addFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.clearFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getCtrlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getCtrlTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getEnityID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getFlagsToStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.hasFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.isForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.removeFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.setForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.ReprInjector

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

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx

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

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.isReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_SetTeamStateCtx__gamePlayMask", 
    "_SetTeamStateCtx__isReadyState", 
    "_SetTeamStateCtx__team", 
    "getGamePlayMask", 
    "getRequestType", 
    "getTeam", 
    "isReadyState"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.isReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx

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

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.areSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Resources and Configuration

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isCommentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isOpenedChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.setComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.setOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.base.legacy.ctx._CTRL_ENTITY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.legacy.ctx._FUNCTIONAL_FLAG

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

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.ctx._REQUEST_TYPE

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

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.legacy.ctx.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.legacy.ctx.truncate_utf8

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (utf8str, maxbytes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- gui.prb_control.entities.base.legacy.ctx - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.ctx._REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.setErrorString (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getLastErrorString (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.getDivision (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.isDivisionChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx._FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getGroups (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.isCommentChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isOpened (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.areSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isCommentChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.setOpened (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.setComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isOpenedChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getPrbClusterId (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx.getPrbID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx.getGroup (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.isOpened (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.isOpenedChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx._CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getGroup (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx.getPrbTypeName (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.hasFlags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getCtrlTypeName (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getEnityID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.clearFlags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.setForced (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.removeFlags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.addFlags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.isForced (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getFlagsToStrings (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.isReadyState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getGamePlayMask (Runtime class dictionary)