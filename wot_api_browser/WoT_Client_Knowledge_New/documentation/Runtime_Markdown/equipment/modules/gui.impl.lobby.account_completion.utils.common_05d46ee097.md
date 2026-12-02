# gui.impl.lobby.account_completion.utils.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_completion.utils.common
- **Objects:** 82
- **Updated:** 2026-12-02 11:10:20

## Objects

### gui.impl.lobby.account_completion.utils.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_completion/utils/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "Currency", 
    "DISABLE_BUTTON_TIME", 
    "EMAIL_CONFIRMATION_QUEST_ID", 
    "EVENT_BUS_SCOPE", 
    "IEventsCache", 
    "R", 
    "RESTRICTED_REQUEST_MIN_TIME", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "_BONUSES_ORDER", 
    "_createSteamEmailConfirmBonuses", 
    "_getSteamEmailConfirmBonusesFromQuest", 
    "_keyBonusesOrder", 
    "dependency", 
    "events", 
    "fillRewards", 
    "first", 
    "g_eventBus", 
    "getDefaultBonusPacker", 
    "getEmailConfirmationQuest", 
    "getNonQuestBonuses", 
    "getSteamEmailConfirmBonuses", 
    "openMenu", 
    "packMissionsBonusModelAndTooltipData", 
    "showAccountAlreadyHasEmail", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_completion.utils.common.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.account_completion.utils.common.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.account_completion.utils.common.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.account_completion.utils.common.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.account_completion.utils.common.DISABLE_BUTTON_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

90

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_completion.utils.common.EMAIL_CONFIRMATION_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

email_confirmation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache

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

### gui.impl.lobby.account_completion.utils.common.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.account_completion.utils.common.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_completion.utils.common.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.account_completion.utils.common.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.lobby.account_completion.utils.common.RESTRICTED_REQUEST_MIN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_completion.utils.common.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_completion.utils.common.SFViewLoadParams"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_completion.utils.common.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_completion.utils.common._createSteamEmailConfirmBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_completion.utils.common._getSteamEmailConfirmBonusesFromQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common._keyBonusesOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_completion.utils.common.fillRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.account_completion.utils.common.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_completion.utils.common.getDefaultBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_completion.utils.common.getEmailConfirmationQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.getSteamEmailConfirmBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_completion.utils.common.openMenu

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_completion.utils.common.packMissionsBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### gui.impl.lobby.account_completion.utils.common.showAccountAlreadyHasEmail

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.account_completion.utils.common.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.account_completion.utils.common.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.account_completion.utils.common.Currency - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.Currency - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.Currency - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.common.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_completion.utils.common.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.impl.lobby.account_completion.utils.common.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.impl.lobby.account_completion.utils.common.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.impl.lobby.account_completion.utils.common - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.account_completion.utils.common - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.account_completion.utils.common.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)