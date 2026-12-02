# gui.prb_control.prb_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.prb_utils
- **Objects:** 42
- **Updated:** 2026-12-02 11:15:48

## Objects

### gui.prb_control.prb_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/prb_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLES_SELECTOR_ITEMS", 
    "BATTLES_SELECTOR_SQUAD_ITEMS", 
    "BATTLE_CTRL_NAMES", 
    "COLUMN_SETTINGS", 
    "FUNCTIONAL_FLAG", 
    "PRB_CLIENT_COMBINED_IDS", 
    "PREBATTLE_TYPE_TO_QUEUE_TYPE", 
    "QUEUE_TYPE_TO_PREBATTLE_TYPE", 
    "REQUEST_TYPE", 
    "REQUEST_TYPE_NAMES", 
    "SoftException", 
    "_ARENA_GUI_TYPE_BY_QUEUE_TYPE", 
    "_FUNCTIONAL_FLAG_NAMES", 
    "_logger", 
    "addArenaDescrs", 
    "addArenaGUITypeByQueueType", 
    "addBannerEntryPointLUIRule", 
    "addBannerEntryPointValidatorMethod", 
    "addBattleItemToColumnSelector", 
    "addBattleSelectorItem", 
    "addBattleSelectorSquadItem", 
    "addFunctionalFlags", 
    "addModeSelectorItem", 
    "addPrbClientCombinedIds", 
    "addPrbTypeToQueueType", 
    "addProviderBattleQueueCls", 
    "addQueueTypeToPrbType", 
    "addSquadFinder", 
    "addSupportedEntryByAction", 
    "addSupportedQueues", 
    "addSupportedUnitByType", 
    "addSupportedUnitEntryByAction", 
    "addSupportedUnitEntryByType", 
    "initBattleCtrlIDs", 
    "initGuiTypes", 
    "initHangarGuiConsts", 
    "initPrbTypeToClientID", 
    "initRequestType", 
    "initScaleformGuiTypes", 
    "logging", 
    "registerArenaDescrs", 
    "registerBannerEntryPointLUIRule", 
    "registerBannerEntryPointValidator", 
    "registerBattleQueueProvider", 
    "registerCanSelectPrbEntity", 
    "registerEntryPoint", 
    "registerModeSelectorItem", 
    "registerQueueEntity", 
    "registerSquadFinder", 
    "registerUnitEntity", 
    "registerUnitEntryPoint", 
    "registerUnitEntryPointByType"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.FUNCTIONAL_FLAG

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

### gui.prb_control.prb_utils.REQUEST_TYPE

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

### gui.prb_control.prb_utils.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.prb_utils._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.prb_utils.addArenaDescrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType, arenaDescrClass, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_utils.addArenaGUITypeByQueueType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, arenaGuiType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_utils.addBannerEntryPointLUIRule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, ruleID, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.addBannerEntryPointValidatorMethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, validator, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.addBattleItemToColumnSelector

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName, selectorColumn, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_utils.addBattleSelectorItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName, prbActionConstructor, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_utils.addBattleSelectorSquadItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName, prbActionConstructor, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_utils.addFunctionalFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extFunctionalFlag, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.addModeSelectorItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName, modeSelectorItem, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.prb_utils.addPrbClientCombinedIds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, value, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.prb_control.prb_utils.addPrbTypeToQueueType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, prbType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_utils.addProviderBattleQueueCls

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, providerCls, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_utils.addQueueTypeToPrbType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, prbType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_utils.addSquadFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType, squadFinderClass, rosterClass, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.addSupportedEntryByAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName, prbEntryPoint, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.addSupportedQueues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, prbEntity, canSelectPrbEntityFun, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_utils.addSupportedUnitByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, prbEntity, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.addSupportedUnitEntryByAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName, prbEntryPoint, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.addSupportedUnitEntryByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, prbEntryPoint, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.initBattleCtrlIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_utils.initGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.initHangarGuiConsts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.prb_control.prb_utils.initPrbTypeToClientID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.prb_control.prb_utils.initRequestType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.prb_utils.initScaleformGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.registerArenaDescrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, arenaDescrClass)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_utils.registerBannerEntryPointLUIRule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, ruleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.registerBannerEntryPointValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, validator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.registerBattleQueueProvider

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, providerCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_utils.registerCanSelectPrbEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, itemFun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.prb_utils.registerEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.registerModeSelectorItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName, itemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.prb_utils.registerQueueEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, queueCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_utils.registerSquadFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, squadFinderClass, rosterClass)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.registerUnitEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entityCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.prb_utils.registerUnitEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_utils.registerUnitEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.prb_utils - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.prb_utils.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.prb_utils.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prb_control.prb_utils - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.prb_control.prb_utils.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)