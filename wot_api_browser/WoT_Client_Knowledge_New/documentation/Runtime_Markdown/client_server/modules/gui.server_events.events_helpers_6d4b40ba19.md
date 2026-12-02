# gui.server_events.events_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.events_helpers
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:15

## Objects

### gui.server_events.events_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/events_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 126, 
  "attribute_names": [
    "AWARDS_PER_PAGE", 
    "AWARDS_PER_SINGLE_PAGE", 
    "AwardSheetPresenter", 
    "BATTLE_MATTERS_QUEST_ID", 
    "BATTLE_ROYALE_GROUPS_ID", 
    "BigWorld", 
    "C11nStyleProgressData", 
    "CONST_CONTAINER", 
    "DAILY_QUEST_ID_PREFIX", 
    "EMAIL_CONFIRMATION_QUEST_ID", 
    "EPIC_BATTLE_GROUPS_ID", 
    "EPIC_QUEST_REWARD_ID", 
    "EVENT_STATUS", 
    "EVENT_TYPE", 
    "EventInfoModel", 
    "FINAL_PT_TOKEN_PREFIX", 
    "FINISH_TIME_LEFT_TO_SHOW", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IMarathonEventsController", 
    "MAPS_TRAINING_GROUPS_ID", 
    "MAPS_TRAINING_QUEST_PREFIX", 
    "MARATHON_GROUP_PREFIX", 
    "MENU", 
    "MISSIONS_STATES", 
    "NO_AWARD_LIST_HONOR_POSTFIX", 
    "NO_AWARD_LIST_QUEST_PREFIXES", 
    "PMProgressKeys", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "PREMIUM_GROUP_PREFIX", 
    "PT_TOKEN_PREFIX", 
    "PersonalMissionsNavigation", 
    "PremMissionsSortKey", 
    "QUESTS", 
    "QuestInfoModel", 
    "R", 
    "RANKED_DAILY_GROUP_ID", 
    "RANKED_PLATFORM_GROUP_ID", 
    "RES_ICONS", 
    "START_TIME_LIMIT", 
    "SortKey", 
    "WEEKLY_QUEST_ID_PREFIX", 
    "WeeklyQuestInfo", 
    "_WQ_CONDITION_HEAD", 
    "_WQ_CONDITION_HEAD_LEN", 
    "_WQ_MAIN_SEPARATOR", 
    "_WQ_TOKEN_ITEMS_POS", 
    "_WQ_TOKEN_QUEST_ID_POS", 
    "_ms", 
    "backport", 
    "dailyQuestsSortFunc", 
    "dependency", 
    "deserializeToken", 
    "findFirst", 
    "first", 
    "formatters", 
    "getBoosterQuests", 
    "getC11nQuestsConfig", 
    "getDailyBattleRoyaleGroup", 
    "getDailyEpicGroup", 
    "getDataByC11nQuest", 
    "getEventsData", 
    "getIdxFromQuest", 
    "getIdxFromQuestID", 
    "getLootboxesFromBonuses", 
    "getMarathonPrefix", 
    "getMinutesRoundByTime", 
    "getPremiumGroup", 
    "getRankedDailyGroup", 
    "getRankedPlatformGroup", 
    "getRerollTimeout", 
    "getTankmanRewardQuests", 
    "getWeeklyRerollTimeout", 
    "hasAnySavedProgresses", 
    "hasAtLeastOneAvailableQuest", 
    "hasAtLeastOneCompletedQuest", 
    "i18n", 
    "isACEmailConfirmationQuest", 
    "isAllQuestsCompleted", 
    "isBattleMattersQuestID", 
    "isBattleRoyale", 
    "isC11nQuest", 
    "isChallengeQuest", 
    "isCommonBattleQuest", 
    "isDailyEpic", 
    "isDailyEpicReward", 
    "isDailyQuest", 
    "isDailyQuestsEnable", 
    "isEpicQuestEnabled", 
    "isMapsTraining", 
    "isMapsTrainingQuest", 
    "isMarathon", 
    "isPMAdvancedOperationFinishedQuest", 
    "isPMNoAwardListMilestone", 
    "isPMPoints", 
    "isPMQuestRegExp", 
    "isPlayerAccount", 
    "isPremium", 
    "isPremiumQuestsEnable", 
    "isRankedDaily", 
    "isRankedPlatform", 
    "isRegularQuest", 
    "isRerollEnabled", 
    "isSuitableForPM", 
    "isWeeklyQuest", 
    "isWeeklyQuestsEnable", 
    "makeHtmlString", 
    "missionsSortFunc", 
    "operator", 
    "parseC11nProgressToken", 
    "premMissionsSortFunc", 
    "questsSortFunc", 
    "re", 
    "time", 
    "time_utils", 
    "typing", 
    "validateToken", 
    "weeklyQuestsSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.AWARDS_PER_PAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.AWARDS_PER_SINGLE_PAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.BATTLE_MATTERS_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_matters

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.BATTLE_ROYALE_GROUPS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleroyale_group

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.C11nStyleProgressData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

C11nStyleProgressData(styleID, branch, level)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "branch", 
    "level", 
    "styleID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.C11nStyleProgressData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.C11nStyleProgressData"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.C11nStyleProgressData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11nStyleProgressData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.C11nStyleProgressData"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.C11nStyleProgressData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11nStyleProgressData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.C11nStyleProgressData"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.C11nStyleProgressData.branch

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.C11nStyleProgressData"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.C11nStyleProgressData.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.C11nStyleProgressData"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.C11nStyleProgressData.styleID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.C11nStyleProgressData"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.DAILY_QUEST_ID_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dq:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.EPIC_BATTLE_GROUPS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

frontline_group

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.EVENT_TYPE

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

### gui.server_events.events_helpers.EventInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Equipment and Consumables, Events and Handlers

### gui.server_events.events_helpers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.server_events.events_helpers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.server_events.events_helpers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Events and Handlers

### gui.server_events.events_helpers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache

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

### gui.server_events.events_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.events_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.MARATHON_GROUP_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

marathon:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.events_helpers.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.server_events.events_helpers.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.MISSIONS_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "DISABLED", 
    "EVENT_STATUS", 
    "FULL_COMPLETED", 
    "IN_PROGRESS", 
    "IS_ON_PAUSE", 
    "NONE", 
    "NOT_AVAILABLE", 
    "WRONG_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.PT_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token:pt:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.PersonalMissionsNavigation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PersonalMissionsNavigation__navigationInfo", 
    "_PersonalMissionsNavigation__onProgressUpdated", 
    "_PersonalMissionsNavigation__setWWISEGlobal", 
    "_dispose", 
    "_eventsCache", 
    "_lobbyCtx", 
    "_onSettingsChanged", 
    "_populate", 
    "getBranch", 
    "getChain", 
    "getChainID", 
    "getOperation", 
    "getOperationID", 
    "setBranch", 
    "setChainID", 
    "setOperationID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.PersonalMissionsNavigation._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.PersonalMissionsNavigation._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.PersonalMissionsNavigation.getChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.PersonalMissionsNavigation.getOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.events_helpers.PremMissionsSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "item"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.PremMissionsSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.PremMissionsSortKey"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.QuestInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getActiveDateTimeString", 
    "_getCompleteDailyStatus", 
    "_getCompleteKey", 
    "_getCompleteWeeklyKey", 
    "_getCompleteWeeklyStatus", 
    "_getDailyResetStatus", 
    "_getWeeklyResetStatus", 
    "getTimerMsg"
  ], 
  "bases": [
    "gui.server_events.events_helpers.EventInfoModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.QuestInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.QuestInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.QuestInfoModel._getCompleteDailyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completeKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.QuestInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.QuestInfoModel._getCompleteKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.QuestInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.QuestInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completeKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.QuestInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.QuestInfoModel._getDailyResetStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetLabelKey, labeFormatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.QuestInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.QuestInfoModel._getWeeklyResetStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetLabelKey, labeFormatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.QuestInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.QuestInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.QuestInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.R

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

### gui.server_events.events_helpers.RANKED_DAILY_GROUP_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ranked_daily

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS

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

### gui.server_events.events_helpers.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.events_helpers.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.events_helpers.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.events_helpers.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.events_helpers.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.server_events.events_helpers.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.events_helpers.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.events_helpers.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.events_helpers.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.events_helpers.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.events_helpers.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.events_helpers.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.events_helpers.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.events_helpers.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.events_helpers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.events_helpers.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.events_helpers.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.events_helpers.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.events_helpers.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.events_helpers.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.events_helpers.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.events_helpers.SortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.SortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.events_helpers.SortKey"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers._WQ_CONDITION_HEAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

c:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.deserializeToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.getC11nQuestsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.getDataByC11nQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.getEventsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventsTypeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.getIdxFromQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.getIdxFromQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.getLootboxesFromBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.getMarathonPrefix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.getMinutesRoundByTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeLeft)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.getRankedPlatformGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.hasAnySavedProgresses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (savedProgresses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.hasAtLeastOneAvailableQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.hasAtLeastOneCompletedQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.isBattleRoyale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.isCommonBattleQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.isDailyQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.isEpicQuestEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.isMarathon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.isPMAdvancedOperationFinishedQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.isPMPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.isPremiumQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.isWeeklyQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.isWeeklyQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.missionsSortFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (q)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.events_helpers.parseC11nProgressToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.events_helpers.questsSortFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (q)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

## Relationships

- gui.server_events.events_helpers.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.EventInfoModel._getStatus (Runtime class dictionary)
- gui.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getResource (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.server_events.events_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.events_helpers.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.server_events.events_helpers.PremMissionsSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.server_events.events_helpers.PremMissionsSortKey - **DECLARES_METHOD** -> gui.server_events.events_helpers.PremMissionsSortKey._cmp (Runtime class dictionary)
- gui.server_events.events_helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.server_events.events_helpers - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.server_events.events_helpers.QuestInfoModel - **INHERITS** -> gui.server_events.events_helpers.EventInfoModel (Runtime class __bases__)
- gui.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.QuestInfoModel._getCompleteDailyStatus (Runtime class dictionary)
- gui.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.QuestInfoModel.getTimerMsg (Runtime class dictionary)
- gui.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.QuestInfoModel._getCompleteKey (Runtime class dictionary)
- gui.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.QuestInfoModel._getWeeklyResetStatus (Runtime class dictionary)
- gui.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyKey (Runtime class dictionary)
- gui.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.QuestInfoModel._getDailyResetStatus (Runtime class dictionary)
- gui.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyStatus (Runtime class dictionary)
- gui.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.server_events.events_helpers.QuestInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.server_events.events_helpers - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.server_events.events_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.events_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.events_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.start (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.init (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.update (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.events_helpers.C11nStyleProgressData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.events_helpers.C11nStyleProgressData - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.C11nStyleProgressData.level (Runtime property descriptor)
- gui.server_events.events_helpers.C11nStyleProgressData - **DECLARES_METHOD** -> gui.server_events.events_helpers.C11nStyleProgressData._make (Runtime class dictionary)
- gui.server_events.events_helpers.C11nStyleProgressData - **DECLARES_METHOD** -> gui.server_events.events_helpers.C11nStyleProgressData._replace (Runtime class dictionary)
- gui.server_events.events_helpers.C11nStyleProgressData - **DECLARES_METHOD** -> gui.server_events.events_helpers.C11nStyleProgressData._asdict (Runtime class dictionary)
- gui.server_events.events_helpers.C11nStyleProgressData - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.C11nStyleProgressData.branch (Runtime property descriptor)
- gui.server_events.events_helpers.C11nStyleProgressData - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.C11nStyleProgressData.styleID (Runtime property descriptor)
- gui.server_events.events_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.events_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.server_events.events_helpers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.fini (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.init (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getItems (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.server_events.events_helpers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.server_events.events_helpers.MISSIONS_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.SortKey - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.SortKey - **DECLARES_METHOD** -> gui.server_events.events_helpers.SortKey._cmp (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.header_level (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.browser_customtitle (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.nations (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.tank_params (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.datetime_months_full (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.contextmenu (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.tankmen (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.internetProviderTariff (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.denunciation (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.datetime_months (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.classesShort (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.loading_battletypes (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.internetProviderName (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.levels_roman (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.levels (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.datetime_months_short (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.header_vehicletype (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.server_events.events_helpers.MENU - **DECLARES_METHOD** -> gui.server_events.events_helpers.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation.getOperation (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation._onSettingsChanged (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation.getChain (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation._populate (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation._dispose (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation.setBranch (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation.getChainID (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation._PersonalMissionsNavigation__setWWISEGlobal (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation.getOperationID (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation._PersonalMissionsNavigation__onProgressUpdated (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation.setChainID (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation.getBranch (Runtime class dictionary)
- gui.server_events.events_helpers.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.events_helpers.PersonalMissionsNavigation.setOperationID (Runtime class dictionary)
- gui.server_events.events_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.server_events.events_helpers.AwardSheetPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.AwardSheetPresenter - **DECLARES_METHOD** -> gui.server_events.events_helpers.AwardSheetPresenter.getIcon (Runtime class dictionary)
- gui.server_events.events_helpers.AwardSheetPresenter - **DECLARES_METHOD** -> gui.server_events.events_helpers.AwardSheetPresenter.getPawnedIcon (Runtime class dictionary)
- gui.server_events.events_helpers.AwardSheetPresenter - **DECLARES_METHOD** -> gui.server_events.events_helpers.AwardSheetPresenter.Size (Runtime class dictionary)
- gui.server_events.events_helpers.WeeklyQuestInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.WeeklyQuestInfo - **DECLARES_METHOD** -> gui.server_events.events_helpers.WeeklyQuestInfo.getSpecialConditionIds (Runtime class dictionary)
- gui.server_events.events_helpers.WeeklyQuestInfo - **DECLARES_METHOD** -> gui.server_events.events_helpers.WeeklyQuestInfo._getCondition (Runtime class dictionary)
- gui.server_events.events_helpers.WeeklyQuestInfo - **DECLARES_METHOD** -> gui.server_events.events_helpers.WeeklyQuestInfo._isCondition (Runtime class dictionary)
- gui.server_events.events_helpers.WeeklyQuestInfo - **DECLARES_METHOD** -> gui.server_events.events_helpers.WeeklyQuestInfo.getMainConditionId (Runtime class dictionary)
- gui.server_events.events_helpers - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events.events_helpers - **IMPORTS** -> re (Runtime module namespace reference)
- gui.server_events.events_helpers.PMProgressKeys - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.server_events.events_helpers.PMProgressKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.server_events.events_helpers.PMProgressKeys - **DECLARES_METHOD** -> gui.server_events.events_helpers.PMProgressKeys._member_type_ (Runtime class dictionary)
- gui.server_events.events_helpers - **IMPORTS** -> time (Runtime module namespace reference)
- gui.server_events.events_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.events_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.events_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.IItemsCache.items (Runtime property descriptor)
- gui.server_events.events_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.events_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.events_helpers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IItemsCache.update (Runtime class dictionary)
- gui.server_events.events_helpers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.events_helpers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IItemsCache.init (Runtime class dictionary)
- gui.server_events.events_helpers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.events_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.server_events.events_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.server_events.events_helpers.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.server_events.events_helpers.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.events_helpers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.server_events.events_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.events_helpers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.server_events.events_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.events_helpers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.server_events.events_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.events_helpers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.server_events.events_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.events_helpers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.server_events.events_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.events_helpers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.server_events.events_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.events_helpers.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.events_helpers.QUESTS - **DECLARES_METHOD** -> gui.server_events.events_helpers.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.events_helpers.QUESTS - **DECLARES_METHOD** -> gui.server_events.events_helpers.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.events_helpers.QUESTS - **DECLARES_METHOD** -> gui.server_events.events_helpers.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.events_helpers.QUESTS - **DECLARES_METHOD** -> gui.server_events.events_helpers.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.events_helpers.QUESTS - **DECLARES_METHOD** -> gui.server_events.events_helpers.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.events_helpers.EVENT_STATUS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)