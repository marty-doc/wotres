# gui.server_events.cond_formatters.requirements

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.cond_formatters.requirements
- **Objects:** 261
- **Updated:** 2026-12-02 11:16:10

## Objects

### gui.server_events.cond_formatters.requirements

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/cond_formatters/requirements.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "AccountDossierRequirementFormatter", 
    "AccountRequirementsFormatter", 
    "AndGroup", 
    "ConditionFormatter", 
    "ConditionsFormatter", 
    "EVENT_TYPE", 
    "GROUP_TYPE", 
    "GlobalRatingRequirementFormatter", 
    "HasReceivedMultipliedXPFormatter", 
    "IEventsCache", 
    "IGR_TYPE", 
    "IItemsCache", 
    "IS_CHINA", 
    "IgrTypeRequirementFormatter", 
    "InClanRequirementFormatter", 
    "PremiumAccountFormatter", 
    "PremiumPlusAccountFormatter", 
    "R", 
    "RES_ICONS", 
    "RecursiveFormatter", 
    "RecursiveGroupFormatter", 
    "SingleGroupFormatter", 
    "SoftException", 
    "TOKEN_SIZES", 
    "TQAccountRequirementsFormatter", 
    "TQRecursiveGroupFormatter", 
    "TokenGatheringRequirementFormatter", 
    "VehicleConditionAdapter", 
    "VehicleGroupAdapter", 
    "VehicleGroupAndAdapter", 
    "VehicleGroupOrAdapter", 
    "VehiclesRequirementFormatter", 
    "WotPlusFormatter", 
    "_getAdapter", 
    "_isVehicleConditionAvailable", 
    "backport", 
    "dependency", 
    "first", 
    "getSeparatorBlock", 
    "icons", 
    "int2roman", 
    "makeHtmlString", 
    "ms", 
    "nations", 
    "packText", 
    "packTokenProgress", 
    "packTokens", 
    "prepareAccountConditionsGroup", 
    "relate", 
    "text_styles", 
    "types"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.AccountDossierRequirementFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_dossierBlock2BattleMode", 
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.AccountDossierRequirementFormatter._dossierBlock2BattleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.AccountDossierRequirementFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.server_events.cond_formatters.requirements.AccountDossierRequirementFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, event, styler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.AccountDossierRequirementFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getFormattedField", 
    "_getGroupFormatter", 
    "_packCondition", 
    "_packConditions", 
    "_processRequirements", 
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter._getGroupFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter._processRequirements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (requirements)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.AndGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions._ConditionsGroup"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.AndGroup._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.AndGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_format", 
    "_getSortKey", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.ConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionFormatter._getSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.ConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.ConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "addFormatter", 
    "format", 
    "getConditionFormatter", 
    "hasFormatter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionsFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionsFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionsFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionsFormatter.addFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionsFormatter.getConditionFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ConditionsFormatter.hasFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.GROUP_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "AND", 
    "OR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.GlobalRatingRequirementFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.GlobalRatingRequirementFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, event, styler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.GlobalRatingRequirementFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.HasReceivedMultipliedXPFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "format", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.HasReceivedMultipliedXPFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, event, styler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.HasReceivedMultipliedXPFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.cond_formatters.requirements.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.requirements.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IGR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.requirements.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.requirements.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.requirements.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IgrTypeRequirementFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.IgrTypeRequirementFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, event, styler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.IgrTypeRequirementFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.InClanRequirementFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "format", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.InClanRequirementFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, event, styler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.InClanRequirementFormatter"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.PremiumAccountFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.cond_formatters.requirements.PremiumAccountFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, event, styler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.PremiumAccountFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.cond_formatters.requirements.PremiumPlusAccountFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.cond_formatters.requirements.PremiumPlusAccountFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, event, styler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.PremiumPlusAccountFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.cond_formatters.requirements.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.server_events.cond_formatters.requirements.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.cond_formatters.requirements.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.cond_formatters.requirements.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.cond_formatters.requirements.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.cond_formatters.requirements.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.cond_formatters.requirements.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.cond_formatters.requirements.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.cond_formatters.requirements.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.requirements.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.RecursiveFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "createGatheringFormatters"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RecursiveFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RecursiveFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RecursiveFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RecursiveFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RecursiveFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RecursiveFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RecursiveFormatter.createGatheringFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RecursiveFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getIcon", 
    "_iconize", 
    "_processNonGroupConditions", 
    "_styler", 
    "conclusion", 
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.requirements.RecursiveFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter._getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter._iconize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isAvailable, isNested, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter._processNonGroupConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branch, isNested, isAvailable, separator, isInOrGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter._styler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isRequirementMet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter.conclusion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, event, requirements, passed, total)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.SingleGroupFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "_styler", 
    "conclusion", 
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.SingleGroupFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.SingleGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.SingleGroupFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.SingleGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.SingleGroupFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.SingleGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.SingleGroupFormatter._styler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isRequirementMet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.SingleGroupFormatter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.SingleGroupFormatter.conclusion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, event, requirements, passed, total)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.SingleGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.SingleGroupFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.SingleGroupFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.SoftException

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.cond_formatters.requirements.TOKEN_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.TQAccountRequirementsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getGroupFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.TQAccountRequirementsFormatter._getGroupFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.TQAccountRequirementsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.TQRecursiveGroupFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "eventsCache", 
    "format", 
    "gather", 
    "isAvailable"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter.gather

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.VehicleConditionAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getName", 
    "getValue", 
    "isAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehicleConditionAdapter.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.VehicleConditionAdapter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehicleConditionAdapter.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.VehicleConditionAdapter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehicleConditionAdapter.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.VehicleConditionAdapter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehicleGroupAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getSortedItems", 
    "isEmpty"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.requirements.VehicleConditionAdapter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehicleGroupAdapter.getSortedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.VehicleGroupAdapter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehicleGroupAdapter.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.VehicleGroupAdapter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehicleGroupAndAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isAvailable"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.requirements.VehicleGroupAdapter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehicleGroupAndAdapter.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.VehicleGroupAndAdapter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehicleGroupOrAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isAvailable"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.requirements.VehicleGroupAdapter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehicleGroupOrAdapter.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.VehicleGroupOrAdapter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehiclesRequirementFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.VehiclesRequirementFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, event, styler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.VehiclesRequirementFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.WotPlusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.WotPlusFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, event, styler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.requirements.WotPlusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements._getAdapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (condition, suitableVehicles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements._isVehicleConditionAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (condition, suitableVehicles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.requirements.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.getSeparatorBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupType=and)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.packText

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.cond_formatters.requirements.packTokenProgress

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.packTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokens)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.prepareAccountConditionsGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditions, event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.requirements.relate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (relation, value, label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.cond_formatters.requirements.RecursiveFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.RecursiveFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RecursiveFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RecursiveFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RecursiveFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RecursiveFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RecursiveFormatter.createGatheringFormatters (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RecursiveFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RecursiveFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.ConditionFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.ConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.ConditionFormatter._getSortKey (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.ConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.ConditionFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.ConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.ConditionFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter.isAvailable (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.TokenGatheringRequirementFormatter.gather (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getResource (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.server_events.cond_formatters.requirements.VehiclesRequirementFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.VehiclesRequirementFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.VehiclesRequirementFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.TQRecursiveGroupFormatter - **INHERITS** -> gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.server_events.cond_formatters.requirements.TOKEN_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.AndGroup - **INHERITS** -> gui.server_events.conditions._ConditionsGroup (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.AndGroup - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.AndGroup._isAvailable (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.ConditionsFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.ConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.ConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.ConditionsFormatter.addFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.ConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.ConditionsFormatter.hasFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.ConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.ConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.PremiumAccountFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.PremiumAccountFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.PremiumAccountFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.InClanRequirementFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.InClanRequirementFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.InClanRequirementFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter - **INHERITS** -> gui.server_events.cond_formatters.requirements.RecursiveFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter._iconize (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter._processNonGroupConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter._styler (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter._getIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.RecursiveGroupFormatter.conclusion (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.PremiumPlusAccountFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.PremiumPlusAccountFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.PremiumPlusAccountFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.server_events.cond_formatters.requirements.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.requirements.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.requirements.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.requirements.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.requirements.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.start (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.requirements.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.init (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.update (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.WotPlusFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.WotPlusFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.WotPlusFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.GlobalRatingRequirementFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.GlobalRatingRequirementFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.GlobalRatingRequirementFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.VehicleGroupOrAdapter - **INHERITS** -> gui.server_events.cond_formatters.requirements.VehicleGroupAdapter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.VehicleGroupOrAdapter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.VehicleGroupOrAdapter.isAvailable (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.GROUP_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements - **IMPORTS** -> types (Runtime module namespace reference)
- gui.server_events.cond_formatters.requirements - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.cond_formatters.requirements.VehicleGroupAndAdapter - **INHERITS** -> gui.server_events.cond_formatters.requirements.VehicleGroupAdapter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.VehicleGroupAndAdapter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.VehicleGroupAndAdapter.isAvailable (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.TQAccountRequirementsFormatter - **INHERITS** -> gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.TQAccountRequirementsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.TQAccountRequirementsFormatter._getGroupFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.SingleGroupFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.SingleGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.SingleGroupFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.SingleGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.SingleGroupFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.SingleGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.SingleGroupFormatter._styler (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.SingleGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.SingleGroupFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.SingleGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.SingleGroupFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.SingleGroupFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.SingleGroupFormatter.conclusion (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.HasReceivedMultipliedXPFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.HasReceivedMultipliedXPFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.HasReceivedMultipliedXPFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IgrTypeRequirementFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.IgrTypeRequirementFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IgrTypeRequirementFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter._getGroupFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter._processRequirements (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.requirements.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.cond_formatters.requirements.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.requirements.IItemsCache.items (Runtime property descriptor)
- gui.server_events.cond_formatters.requirements.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.requirements.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.cond_formatters.requirements.IItemsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IItemsCache.update (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IItemsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IItemsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IItemsCache.init (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.IItemsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.VehicleConditionAdapter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.VehicleConditionAdapter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.VehicleConditionAdapter.isAvailable (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.VehicleConditionAdapter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.VehicleConditionAdapter.getName (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.VehicleConditionAdapter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.VehicleConditionAdapter.getValue (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.VehicleGroupAdapter - **INHERITS** -> gui.server_events.cond_formatters.requirements.VehicleConditionAdapter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.VehicleGroupAdapter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.VehicleGroupAdapter.isEmpty (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.VehicleGroupAdapter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.VehicleGroupAdapter.getSortedItems (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.server_events.cond_formatters.requirements.AccountDossierRequirementFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.requirements.AccountDossierRequirementFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.AccountDossierRequirementFormatter._dossierBlock2BattleMode (Runtime class dictionary)
- gui.server_events.cond_formatters.requirements.AccountDossierRequirementFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.requirements.AccountDossierRequirementFormatter.format (Runtime class dictionary)