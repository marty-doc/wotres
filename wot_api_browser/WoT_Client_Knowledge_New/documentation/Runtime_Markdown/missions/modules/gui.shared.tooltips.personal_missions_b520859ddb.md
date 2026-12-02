# gui.shared.tooltips.personal_missions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Missions and Objectives
- **Identifier:** REPL://module/gui.shared.tooltips.personal_missions
- **Objects:** 350
- **Updated:** 2026-12-02 11:17:19

## Objects

### gui.shared.tooltips.personal_missions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/tooltips/personal_missions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ALLIANCES_TAGS_ORDER", 
    "ALLIANCE_IDS", 
    "AWARDS_SIZES", 
    "AwardSheetPresenter", 
    "BADGES_ICONS", 
    "BADGES_STRIPS_ICONS", 
    "BLOCKS_TOOLTIP_TYPES", 
    "BadgeTooltipData", 
    "BasicFreeSheetTooltip", 
    "BlocksTooltipData", 
    "CompletionTokensBonusFormatter", 
    "FreeSheetNotEnoughTooltip", 
    "FreeSheetReturnTooltip", 
    "FreeSheetTooltip", 
    "FreeSheetUsedTooltip", 
    "GUI_NATIONS", 
    "HANGAR_HEADER_QUESTS", 
    "HANGAR_HEADER_QUESTS_TO_PM_BRANCH", 
    "ICON_TEXT_FRAMES", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "LoyalServiceTooltipData", 
    "NATIONS", 
    "OperationPostponedTooltipData", 
    "OperationState", 
    "OperationTooltipData", 
    "OperationsChainDetailsTooltipData", 
    "PERSONAL_MISSIONS", 
    "PERSONAL_MISSIONS_ALIASES", 
    "PMTooltipConditionsFormatters", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "PersonalMissionInfoTooltipData", 
    "PersonalMissionPreviewTooltipData", 
    "PersonalMissionsMapRegionTooltipData", 
    "R", 
    "RES_ICONS", 
    "TOOLTIPS", 
    "TOOLTIP_TYPE", 
    "TankModuleTooltipData", 
    "TankwomanTooltipData", 
    "TooltipOperationAwardComposer", 
    "TooltipPostponedOperationAwardComposer", 
    "UniqueCamouflageTooltip", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "doesTextExist", 
    "findFirst", 
    "first", 
    "formatCompleteCount", 
    "formatters", 
    "g_currentVehicle", 
    "getNationsFilterAssetPath", 
    "getNationsForChain", 
    "getOperationStatus", 
    "getPMInstalledVehDetails", 
    "getPersonalMissionsOperationTooltipsPacker", 
    "getPlayerName", 
    "icons", 
    "isOperationAvailableByVehicles", 
    "iteritems", 
    "itervalues", 
    "missions_helper", 
    "text_styles", 
    "typing", 
    "wasOperationActivatedBefore"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.AwardSheetPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "Size", 
    "_AwardSheetPresenter__navigation", 
    "getIcon", 
    "getPawnedIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.AwardSheetPresenter.Size

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.AwardSheetPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.AwardSheetPresenter.getIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.AwardSheetPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.AwardSheetPresenter.getPawnedIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.AwardSheetPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.BADGES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.BADGES_STRIPS_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "X100", 
    "X64", 
    "X68"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.BLOCKS_TOOLTIP_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "ALIGN_CENTER", 
    "ALIGN_LEFT", 
    "ALIGN_RIGHT", 
    "LAYOUT_HORIZONTAL", 
    "LAYOUT_VERTICAL", 
    "TOOLTIP_ABILITY_BATTLE_RANK_BLOCK", 
    "TOOLTIP_ABILITY_BATTLE_RANK_ITEM_BLOCK", 
    "TOOLTIP_ACTION_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_ADVANCED_CLIP_BLOCK_LINKAGE", 
    "TOOLTIP_ADVANCED_KEY_BLOCK_LINKAGE", 
    "TOOLTIP_ATLASICON_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_BADGE_INFO_BLOCK_LINKAGE", 
    "TOOLTIP_BATTLE_ROYALE_META_LEVEL_BLOCK_LINKAGE", 
    "TOOLTIP_BLUEPRINT_BLOCK_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_COMPLEX_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_ELITE_VEHICLE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_LOCK_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_NORMAL_VEHICLE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WHITE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WIDE_AWARD_BIG_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WIDE_AWARD_SMALL_BG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_AWARD_BG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_GOLD_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_GRAY_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_VIOLET_BIG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_VIOLET_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_YELLOW_LIGHT_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_YELLOW_LINKAGE", 
    "TOOLTIP_COMPOUND_PRICE_BLOCK_LINKAGE", 
    "TOOLTIP_COUNTER_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_CREW_SKILLS_BLOCK_LINKAGE", 
    "TOOLTIP_CUSTOMIZATION_ITEM_PROPERTY_BLOCK_LINKAGE", 
    "TOOLTIP_DASHLINE_ITEM_PRICE_BLOCK_LINKAGE", 
    "TOOLTIP_EPIC_BATTLE_META_LEVEL_BLOCK_LINKAGE", 
    "TOOLTIP_EPIC_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_GROUP_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGETEXT_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_NON_HISTORICAL_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_RARITY_HEADER_LINKAGE", 
    "TOOLTIP_IMAGE_TEXT_BLOCK_PROGRESSIVE_LINKAGE", 
    "TOOLTIP_ITEM_TITLE_DESC_BLOCK_LANKAGE", 
    "TOOLTIP_META_LEVEL_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_OPT_DEVICE_SLOT_BLOCK", 
    "TOOLTIP_QUEST_OR_CONDITION_BLOCK_LINKAGE", 
    "TOOLTIP_QUEST_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_QUEST_REWARD_ITEM_BLOCK_LINKAGE", 
    "TOOLTIP_RANK_BLOCK_LINKAGE", 
    "TOOLTIP_RENDERER_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_SALE_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_SESSION_STATS_EFFICIENCY_PARAM_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_BATTLE_EFFICIENCY_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_BATTLE_RESULTS_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_HEADER_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_STATUS_BLOCK", 
    "TOOLTIP_STATUS_DELTA_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_BETWEEN_LINE_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_TWO_COL_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_TWO_COL_WITH_ICONS_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_WITH_ICON_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_WITH_BG_BLOCK_LINKAGE", 
    "TOOLTIP_TILE_LIST_BLOCK_LINKAGE", 
    "TOOLTIP_TITLE_BLOCK_LINKAGE", 
    "TOOLTIP_TITLE_DESC_PARAMETER_WITH_ICON_BLOCK_LINKAGE", 
    "TOOLTIP_VEHICLE_HEADER_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.BadgeTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BadgeTooltipData__getImageBlock", 
    "_BadgeTooltipData__itemsCache", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.BadgeTooltipData._BadgeTooltipData__getImageBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.BadgeTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.BadgeTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.BadgeTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFooterBlock", 
    "_getInfoBlock"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.FreeSheetTooltip"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip._getFooterBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip._getInfoBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInfoBlock"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.FreeSheetTooltip"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip._getInfoBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.FreeSheetTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescriptionBlock", 
    "_getFooterBlock", 
    "_getMainBlock"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.FreeSheetTooltip._getDescriptionBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.FreeSheetTooltip._getFooterBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.FreeSheetTooltip._getMainBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDescriptionBlock"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip._getDescriptionBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.HANGAR_HEADER_QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "HANGAR_QUEST_FLAG_LINKAGE", 
    "QUEST_GROUP_BATTLE_PASS", 
    "QUEST_GROUP_COMMON", 
    "QUEST_GROUP_EVENTS", 
    "QUEST_GROUP_MARATHON", 
    "QUEST_GROUP_PERSONAL", 
    "QUEST_GROUP_RANKED_DAILY", 
    "QUEST_TYPE_BATTLE_ROYALE", 
    "QUEST_TYPE_COMMON", 
    "QUEST_TYPE_EVENT", 
    "QUEST_TYPE_MAPBOX", 
    "QUEST_TYPE_MARATHON", 
    "QUEST_TYPE_PERSONAL_PM2", 
    "QUEST_TYPE_PERSONAL_REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.tooltips.personal_missions.ICON_TEXT_FRAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "ACTION_XP_FACTOR", 
    "ALERT", 
    "ARROW_DOWN", 
    "ARROW_DOWN_DISABLED", 
    "ARROW_UP", 
    "ATTENTION", 
    "BONUS_BATTLE", 
    "BPBIT", 
    "BPCOIN", 
    "CLASS1", 
    "CLASS2", 
    "CLASS3", 
    "CLASS4", 
    "CREDITS", 
    "CREDITS_BIG", 
    "CRYSTAL", 
    "DEFRES", 
    "DOUBLE_XP_FACTOR", 
    "ELITE", 
    "ELITE_TANK_XP", 
    "ELITE_XP", 
    "EMPTY", 
    "EQUIP_COIN", 
    "EQUIP_COIN_BIG", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG", 
    "GOLD_DISCOUNT", 
    "LOCK", 
    "RANKED_POINTS", 
    "RENTALS", 
    "REWARD_SHEET", 
    "TANK_DAILYXPFACTOR", 
    "TANK_UNLOCK_PRICE", 
    "TRADE", 
    "VCOIN", 
    "WDR_COIN", 
    "XP", 
    "XP_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.IEventsCache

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

### gui.shared.tooltips.personal_missions.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.shared.tooltips.personal_missions.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.shared.tooltips.personal_missions.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.shared.tooltips.personal_missions.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.NATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ALL_ENUM", 
    "ALL_GENETIVECASE_ENUM", 
    "CHINA", 
    "CHINA_GENETIVECASE", 
    "CZECH", 
    "CZECH_GENETIVECASE", 
    "FRANCE", 
    "FRANCE_GENETIVECASE", 
    "GERMANY", 
    "GERMANY_GENETIVECASE", 
    "ITALY", 
    "ITALY_GENETIVECASE", 
    "JAPAN", 
    "JAPAN_GENETIVECASE", 
    "POLAND", 
    "POLAND_GENETIVECASE", 
    "SWEDEN", 
    "SWEDEN_GENETIVECASE", 
    "UK", 
    "UK_GENETIVECASE", 
    "USA", 
    "USA_GENETIVECASE", 
    "USSR", 
    "USSR_GENETIVECASE", 
    "all", 
    "genetiveCase"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.NATIONS.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.NATIONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.NATIONS.genetiveCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.NATIONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationPostponedTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getAwardsBlock", 
    "_getMissionsBlock", 
    "_getStatusBlock", 
    "_getTooltipFormatter", 
    "_lobbyCtx"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.OperationTooltipData"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getAwardsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationPostponedTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getMissionsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationPostponedTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getStatusBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationPostponedTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getTooltipFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationPostponedTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE", 
    "AVAILABLE", 
    "COMPLETED", 
    "COMPLETED_WITH_HONORS", 
    "LOCKED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "PROGRESS_COUNT_TEMPLATE", 
    "_OperationTooltipData__eventsCache", 
    "_OperationTooltipData__settingsCore", 
    "_getAwardsBlock", 
    "_getMissionsBlock", 
    "_getOperationCompletionTokensCount", 
    "_getOperationCompletionTokensDescription", 
    "_getOperationOperationStateIcon", 
    "_getStatusBlock", 
    "_getTitleBlock", 
    "_getTooltipFormatter", 
    "_isOperationInProgress", 
    "_isOperationPaused", 
    "_isOperationUnavailable", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._getAwardsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._getMissionsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationCompletionTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationCompletionTokensDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationOperationStateIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._getStatusBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._getTitleBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._getTooltipFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "AWARDS_1_LINKAGE", 
    "AWARDS_2_LINKAGE", 
    "AWARDS_3_LINKAGE", 
    "AWARDS_4_LINKAGE", 
    "AWARDS_CMP_LINKAGES", 
    "BADGES_1_LINKAGE", 
    "BADGES_2_LINKAGE", 
    "BADGES_3_LINKAGE", 
    "BADGES_4_LINKAGE", 
    "BADGES_5_LINKAGE", 
    "BADGES_CMP_LINKAGES", 
    "CHAIN_BTN_LINKACGE", 
    "FREE_SHEET_PM2_POPOVER", 
    "FREE_SHEET_POPOVER", 
    "OPERATION_COMPLETE_FULL_STATE", 
    "OPERATION_COMPLETE_STATE", 
    "OPERATION_CURRENT_STATE", 
    "OPERATION_DISABLED_STATE", 
    "OPERATION_LOCKED_STATE", 
    "OPERATION_MAIN_AWARD_LINKAGE", 
    "OPERATION_NO_VEHICLE_STATE", 
    "OPERATION_PAUSED_STATE", 
    "OPERATION_POSTPONED_STATE", 
    "OPERATION_STATES", 
    "OPERATION_UNLOCKED_STATE", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_1_ID", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_2_ID", 
    "PERONAL_MISSIONS_PM_TYPE_PERSONAL_MISSION_2", 
    "PERONAL_MISSIONS_PM_TYPE_REGULAR", 
    "PERSONAL_MISSIONS2_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_LINKAGE", 
    "PERSONAL_MISSIONS_MAP_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_OPERATIONS", 
    "PERSONAL_MISSIONS_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_OPERATION_AWARDS_SCREEN_ALIAS", 
    "PERSONAL_MISSIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_PLAN_AT_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_HT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_LT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_MT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_1_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_2_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_QUEST_AWARD_SCREEN_ALIAS", 
    "PERSONAL_MISSION_BROWSER_VIEW_ALIAS", 
    "PERSONAL_MISSION_FIRST_ENTRY_AWARD_VIEW_ALIAS", 
    "PM_S1_PLAN_1_URL", 
    "PM_S1_PLAN_2_URL", 
    "PM_S1_PLAN_3_URL", 
    "PM_S1_PLAN_4_URL", 
    "PM_S1_PLAN_5_URL", 
    "PM_S2_PLAN_1_LINKAGE", 
    "PM_S2_PLAN_1_URL", 
    "PM_S2_PLAN_2_LINKAGE", 
    "PM_S2_PLAN_2_URL", 
    "PM_S2_PLAN_3_LINKAGE", 
    "PM_S2_PLAN_3_URL", 
    "PM_S2_PLAN_4_LINKAGE", 
    "PM_S2_PLAN_4_URL", 
    "POST_BATTLE_STATE_DONE", 
    "POST_BATTLE_STATE_FAILED", 
    "POST_BATTLE_STATE_FULL_DONE", 
    "POST_BATTLE_STATE_IN_PROGRESS", 
    "POST_BATTLE_STATE_NONE", 
    "REGION_COMPLETED", 
    "REGION_DISABLED", 
    "REGION_FULLY_COMPLETED", 
    "REGION_IN_PROGRESS", 
    "REGION_NOT_AVAILABLE", 
    "REGION_NOT_COMPLETED", 
    "REGION_ON_PAUSE", 
    "REGION_STATES", 
    "TANK_GIRLS_POPOVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_CONDITION", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters._CONDITION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_CONDITION(icon, title, isInOrGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_eventsCache", 
    "_getDescriptionBlock", 
    "_getLimiterBlock", 
    "_getTitleBlock", 
    "_getWarningBlock", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getDescriptionBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, localizationKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getLimiterBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, localizationKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getTitleBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getWarningBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, localizationKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getPersonalMission"
  ], 
  "bases": [
    "gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData._getPersonalMission

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.shared.tooltips.personal_missions.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.tooltips.personal_missions.RES_ICONS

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.personal_missions.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.tooltips.personal_missions.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.tooltips.personal_missions.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.shared.tooltips.personal_missions.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.tooltips.personal_missions.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.tooltips.personal_missions.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** User Interface, Equipment and Consumables, File System and Packages, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.tooltips.personal_missions.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.tooltips.personal_missions.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TOOLTIPS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.shared.tooltips.personal_missions.TOOLTIP_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_ATTR", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_SELECTOR_INFO", 
    "BATTLE_ROYALE_WIDGET_INFO", 
    "BLUEPRINTS", 
    "BOOSTER", 
    "CLAN_PROFILE", 
    "CONTACT", 
    "CONTROL", 
    "CREW_BOOK", 
    "CREW_BUNDLE", 
    "CREW_SKIN", 
    "CYBER_SPORT", 
    "DEMOUNT_KIT", 
    "EFFICIENCY", 
    "EPIC_BATTLE_GIFT_TOKEN", 
    "EPIC_QUESTS", 
    "EPIC_RANK_UNLOCK", 
    "EPIC_SKILL_INFO", 
    "EQUIPMENT", 
    "FAKE", 
    "FORTIFICATIONS", 
    "FRONTLINE", 
    "HANGAR_TUTORIAL", 
    "IGR", 
    "MAP", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_SELECTOR_INFO", 
    "MARATHON", 
    "MODULE", 
    "NOT_RECRUITED_TANKMAN", 
    "PRIVATE_QUESTS", 
    "QUESTS", 
    "RANKED_CALENDAR_DAY", 
    "RANKED_CALENDAR_DAY_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_RANK", 
    "RANKED_SELECTABLE_REWARD", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_STEP", 
    "RANKED_YEAR_REWARD", 
    "REFERRAL_PROGRAMM", 
    "RESERVE", 
    "SESSION_STATS", 
    "SHELL", 
    "SKILL", 
    "SPECIAL_TANKMAN", 
    "TANKMAN", 
    "TECH_CUSTOMIZATION", 
    "TRADE_IN_INFO", 
    "TRADE_IN_INFO_NOT_AVAILABLE", 
    "TRADE_IN_STATE_NOT_AVAILABLE", 
    "VEHICLE", 
    "VEHICLE_COLLECTOR", 
    "VEHICLE_ELITE_BONUS", 
    "VEHICLE_FILTER", 
    "VEHICLE_HISTORICAL_REFERENCE", 
    "VEH_CMP_CUSTOMIZATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TankModuleTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankModuleTooltipData__getAvailableStatus", 
    "_TankModuleTooltipData__getNotObtainedStatus", 
    "_TankModuleTooltipData__getObtainedStatus", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getAvailableStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pawnsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TankModuleTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getNotObtainedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TankModuleTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getObtainedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TankModuleTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TankModuleTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID, classifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TankModuleTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TankwomanTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TankwomanTooltipData__makeImageBlock", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TankwomanTooltipData._TankwomanTooltipData__makeImageBlock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TankwomanTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TankwomanTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TankwomanTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_bonusSortKey", 
    "_getBonuses", 
    "_getPreformattedTankwomanBonus", 
    "_packBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.MainOperationAwardComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._bonusSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._getPreformattedTankwomanBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "POSTPONE_PERSONAL_MISSION_TOKEN", 
    "_getBonuses", 
    "_getPreformattedTankwomanBonus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.TooltipOperationAwardComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer._getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer._getPreformattedTankwomanBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.doesTextExist

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.tooltips.personal_missions.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.getNationsFilterAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.shared.tooltips.personal_missions.getNationsForChain

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation, chainID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.getOperationStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.getPersonalMissionsOperationTooltipsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.tooltips.personal_missions.getPlayerName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.isOperationAvailableByVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.tooltips.personal_missions.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.personal_missions.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.shared.tooltips.personal_missions.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.level (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.init (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.ISettingsCore.options (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip - **INHERITS** -> gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.FreeSheetUsedTooltip._getDescriptionBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.AwardSheetPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.AwardSheetPresenter - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.AwardSheetPresenter.getIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.AwardSheetPresenter - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.AwardSheetPresenter.getPawnedIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.AwardSheetPresenter - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.AwardSheetPresenter.Size (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.OperationState - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationState._member_type_ (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.TooltipOperationAwardComposer (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer._getPreformattedTankwomanBonus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TooltipPostponedOperationAwardComposer._getBonuses (Runtime class dictionary)
- gui.shared.tooltips.personal_missions - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.HANGAR_HEADER_QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.shared.tooltips.personal_missions.BLOCKS_TOOLTIP_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.start (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.stop (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.init (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.clear (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.update (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IEventsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.UniqueCamouflageTooltip._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getTitleBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getDescriptionBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getLimiterBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionInfoTooltipData._getWarningBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData - **INHERITS** -> gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionPreviewTooltipData._getPersonalMission (Runtime class dictionary)
- gui.shared.tooltips.personal_missions - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions.ICON_TEXT_FRAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TankModuleTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TankModuleTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TankModuleTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TankModuleTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getNotObtainedStatus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TankModuleTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getObtainedStatus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TankModuleTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TankModuleTooltipData._TankModuleTooltipData__getAvailableStatus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BADGES_STRIPS_ICONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.BADGES_ICONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.MainOperationAwardComposer (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._bonusSortKey (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._packBonuses (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._getPreformattedTankwomanBonus (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TooltipOperationAwardComposer._getBonuses (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TOOLTIP_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip - **INHERITS** -> gui.shared.tooltips.personal_missions.FreeSheetTooltip (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip._getFooterBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.FreeSheetNotEnoughTooltip._getInfoBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationsChainDetailsTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._getAwardsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationUnavailable (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationOperationStateIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._getMissionsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._getStatusBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._getTitleBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationCompletionTokensDescription (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._getTooltipFormatter (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._getOperationCompletionTokensCount (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationInProgress (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationTooltipData._isOperationPaused (Runtime class dictionary)
- gui.shared.tooltips.personal_missions - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions.OperationPostponedTooltipData - **INHERITS** -> gui.shared.tooltips.personal_missions.OperationTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.OperationPostponedTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getAwardsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationPostponedTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getTooltipFormatter (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationPostponedTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getMissionsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.OperationPostponedTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.OperationPostponedTooltipData._getStatusBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BadgeTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.BadgeTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BadgeTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BadgeTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BadgeTooltipData._BadgeTooltipData__getImageBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.NATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.NATIONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.NATIONS.genetiveCase (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.NATIONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.NATIONS.all (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TankwomanTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.TankwomanTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TankwomanTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.TankwomanTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.TankwomanTooltipData._TankwomanTooltipData__makeImageBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip - **INHERITS** -> gui.shared.tooltips.personal_missions.FreeSheetTooltip (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.FreeSheetReturnTooltip._getInfoBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.update (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters._CONDITION (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PMTooltipConditionsFormatters.format (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetTooltip - **INHERITS** -> gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.FreeSheetTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.FreeSheetTooltip._getDescriptionBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.FreeSheetTooltip._getMainBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.FreeSheetTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.FreeSheetTooltip._getFooterBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.LoyalServiceTooltipData - **INHERITS** -> gui.shared.tooltips.personal_missions.BadgeTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.LoyalServiceTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.LoyalServiceTooltipData._getDescription (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BlocksTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BlocksTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BlocksTooltipData._getContentMargin (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BlocksTooltipData._setMargins (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BlocksTooltipData._setWidth (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BlocksTooltipData._setContentMargin (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BlocksTooltipData._getHighLightType (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BlocksTooltipData._getWidth (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BlocksTooltipData.addAdvancedBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getTooltip (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getUniqueName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getUserName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._format (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.CompletionTokensBonusFormatter._getImages (Runtime class dictionary)
- gui.shared.tooltips.personal_missions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getOrConditionBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getConditionsTitleBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getTitleBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getAwardsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getAndConditionsBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._PersonalMissionsMapRegionTooltipData__getOperationOperationStateIcon (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getPersonalMission (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.PersonalMissionsMapRegionTooltipData._getStatusBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip._getDescriptionBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip._getInfoBlock (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.BasicFreeSheetTooltip._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.tooltips.personal_missions.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.IItemsCache.items (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.personal_missions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.tooltips.personal_missions.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IItemsCache.update (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IItemsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IItemsCache.init (Runtime class dictionary)
- gui.shared.tooltips.personal_missions.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.personal_missions.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.tooltips.personal_missions - **IMPORTS** -> gui.shared.tooltips.formatters (Runtime module namespace reference)