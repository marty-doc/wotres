# gui.impl.lobby.winback.winback_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.winback.winback_helpers
- **Objects:** 176
- **Updated:** 2026-12-02 11:14:13

## Objects

### gui.impl.lobby.winback.winback_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/winback/winback_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "BlueprintTypes", 
    "Enum", 
    "GOODIE_VARIETY", 
    "IEventsCache", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWinbackController", 
    "OrderedDict", 
    "RESOURCES", 
    "RewardName", 
    "SELECTABLE_BONUS_NAME", 
    "SelectableTypes", 
    "TOKEN_TO_REWARD_MAPPING", 
    "WinbackQuestTypes", 
    "_logger", 
    "conditions", 
    "deepcopy", 
    "defaultdict", 
    "dependency", 
    "extendLastQuestBonuses", 
    "filterWinbackQuests", 
    "findFirst", 
    "first", 
    "getDiscountFromBlueprint", 
    "getDiscountFromGoody", 
    "getFragmentType", 
    "getLastWinbackQuestData", 
    "getLevelFromSelectableToken", 
    "getMergedBonusesFromDicts", 
    "getNonCompensationToken", 
    "getSortedWinbackQuests", 
    "getWinbackCompletedQuestsCount", 
    "getWinbackQuestsData", 
    "logging", 
    "mergeBonuses", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.Enum"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.Enum"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.GOODIE_VARIETY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.winback.winback_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IItemsCache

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

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.winback.winback_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.winback.winback_helpers.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.winback.winback_helpers.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.winback.winback_helpers.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.winback.winback_helpers.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.RewardName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "SELECTABLE_VEHICLE_DISCOUNT", 
    "SELECTABLE_VEHICLE_FOR_GIFT", 
    "VEHICLE_DISCOUNT", 
    "VEHICLE_FOR_GIFT", 
    "VEHICLE_FOR_RENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_helpers.RewardName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.RewardName"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.winback.winback_helpers.SELECTABLE_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

selectableBonus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.SelectableTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BLUEPRINTS", 
    "DISCOUNT", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.WinbackQuestTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPENSATION", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.WinbackQuestTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.WinbackQuestTypes"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers._logger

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

### gui.impl.lobby.winback.winback_helpers.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.winback.winback_helpers.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.defaultdict"
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.extendLastQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.filterWinbackQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questsPairs, countCompletedQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.getDiscountFromBlueprint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.getDiscountFromGoody

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.getFragmentType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ifragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.getLastWinbackQuestData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sortedQuests, winBackData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.getLevelFromSelectableToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.getMergedBonusesFromDicts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusesList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.getNonCompensationToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.winback.winback_helpers.getSortedWinbackQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.getWinbackCompletedQuestsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.getWinbackQuestsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sortedQuests, dailyQuestTokensCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.winback.winback_helpers.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.winback.winback_helpers.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.defaultdict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.defaultdict.copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.winback.winback_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.RewardName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.RewardName - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.RewardName._member_type_ (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.Enum - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.Enum - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_helpers.SelectableTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.impl.lobby.winback.winback_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_helpers.WinbackQuestTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.WinbackQuestTypes - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_helpers.WinbackQuestTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers - **IMPORTS** -> gui.server_events.conditions (Runtime module namespace reference)