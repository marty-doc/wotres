# last_stand.gui.prb_control.entities.squad.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/last_stand.gui.prb_control.entities.squad.entity
- **Objects:** 240
- **Updated:** 2026-12-02 11:21:14

## Objects

### last_stand.gui.prb_control.entities.squad.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "CLIENT_UNIT_CMD", 
    "CURRENT_QUEUE_TYPE_KEY", 
    "DialogButtons", 
    "DifficultyLevel", 
    "EventDialogWindow", 
    "FUNCTIONAL_FLAG", 
    "IDifficultyLevelController", 
    "IEventsCache", 
    "ILSController", 
    "ILSVehicleSelectionController", 
    "ILobbyContext", 
    "LOG_ERROR", 
    "LastStandEntryPoint", 
    "LastStandSquadActionsHandler", 
    "LastStandSquadActionsValidator", 
    "LastStandSquadEntity", 
    "LastStandSquadScheduler", 
    "LastStandSquadSettingsCtx", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "RECENT_PRB_STORAGE", 
    "REQUEST_TYPE", 
    "ResDialogBuilder", 
    "SetDifficultyLevelUnitCtx", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "VehiclesWatcher", 
    "WindowLayer", 
    "absolute_import", 
    "account_helpers", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_eventDispatcher", 
    "getFirstNewStatusUnlockLevel", 
    "json", 
    "prbEntityProperty", 
    "prb_getters", 
    "showHangar", 
    "storage_getter", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.CLIENT_UNIT_CMD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SET_LS_UNIT_DIFFICULTY_LEVEL", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.CURRENT_QUEUE_TYPE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

currentQueueType

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.entity.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.DifficultyLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.DifficultyLevel._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.DifficultyLevel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EventDialogWindow__appLoader", 
    "_EventDialogWindow__getContainerManager", 
    "_EventDialogWindow__onViewLoaded", 
    "_EventDialogWindow__resetBlur", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__getContainerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__resetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.prb_control.entities.squad.entity.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.prb_control.entities.squad.entity.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.prb_control.entities.squad.entity.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.squad.entity.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "selectModeVehicle", 
    "selectVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.selectModeVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_LastStandEntryPoint__difficultyLevelCtrl", 
    "_doCreate", 
    "makeDefCtx", 
    "setExtData"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint.setExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_checkVehicleAmmo", 
    "_isSquadHavePlayersInBattle", 
    "_loadWindow", 
    "_updateSquadCtx", 
    "setUnitChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._checkVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._isSquadHavePlayersInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotPlayer, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._loadWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._updateSquadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initCtx, squadCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler.setUnitChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_LastStandSquadEntity__createUnitLeaveMeta", 
    "_LastStandSquadEntity__difficultyLevelCtrl", 
    "_LastStandSquadEntity__getLeaveSquadBuilder", 
    "_LastStandSquadEntity__showBuilderDialog", 
    "_LastStandSquadEntity__showEventDisabledDialog", 
    "_LastStandSquadEntity__updateQueueTypeFromUnit", 
    "_LastStandSquadEntity__updateVehiclesWatcher", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_onInventoryVehiclesUpdated", 
    "_onLevelsInfoReady", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_setDifficultyLevel", 
    "_showUnitActionNames", 
    "_updateEntityType", 
    "currentQueueType", 
    "doAction", 
    "doBattleQueue", 
    "eventsCache", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "leave", 
    "loadHangar", 
    "lobbyContext", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "prbEntity", 
    "setReserve", 
    "showDialog", 
    "storage", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onInventoryVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onLevelsInfoReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onUnitMemberVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accoundDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._setDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._updateEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.currentQueueType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.setReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_doLeave"
  ], 
  "bases": [
    "last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_arenaUniqueID", 
    "getArenaUniqueID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx.getArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.entity.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.RECENT_PRB_STORAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

recentPrbStorage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.REQUEST_TYPE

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ResDialogBuilder__showBalance", 
    "_extendTemplate", 
    "setMessagesAndButtons", 
    "setShowBalance"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder._extendTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder.setShowBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_queueType", 
    "getQueueType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_SquadEntity__appLoader", 
    "_SquadEntity__clearCustomVehicleStates", 
    "_SquadEntity__resourceSplitter", 
    "_SquadEntity__showDefaultDialog", 
    "_buildPermissions", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_showUnitActionNames", 
    "_updateVehicleState", 
    "_vehicleStateCondition", 
    "canKeepMode", 
    "doSelectAction", 
    "fini", 
    "getSquadLevelBounds", 
    "hasLockedState", 
    "init", 
    "invalidateVehicleStates", 
    "isBalancedSquadEnabled", 
    "loadHangar", 
    "rejoin", 
    "setVehicle", 
    "showDialog", 
    "unit_onUnitRosterChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.entity.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### last_stand.gui.prb_control.entities.squad.entity.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.entity.getFirstNewStatusUnlockLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.squad.entity.storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.squad.entity.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- last_stand.gui.prb_control.entities.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler - **INHERITS** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler._doLeave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._loadWindow (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler.setUnitChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity - **IMPORTS** -> json (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.squad.entity.DifficultyLevel - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.DifficultyLevel - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.DifficultyLevel._member_type_ (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.selectModeVehicle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.activate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.selectVehicle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.deactivate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onServerSettingChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.prbEntity (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.doBattleQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.showDialog (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.setReserve (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.getQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onLevelsInfoReady (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.loadHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._showUnitActionNames (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.leave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.doAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._setDifficultyLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx.getArenaUniqueID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.CLIENT_UNIT_CMD - **INHERITS** -> UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.CLIENT_UNIT_CMD - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint._doCreate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint.setExtData (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint.makeDefCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.storage_getter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.squad.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.squad.entity.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder.setShowBalance (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder._extendTemplate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__getContainerManager (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._finalize (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__onViewLoaded (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._initialize (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__resetBlur (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx.getQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.update (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.clear (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)