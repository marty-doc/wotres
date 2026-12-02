# gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions
- **Objects:** 233
- **Updated:** 2026-12-02 11:13:55

## Objects

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AcyclicNotifier", 
    "AdditionalRewardsTooltip", 
    "AdditionalRewardsTooltipModel", 
    "BackportTooltipWindow", 
    "Configs", 
    "Cumulativable", 
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "R", 
    "SystemMessages", 
    "TooltipData", 
    "ViewComponent", 
    "WeeklyMissions", 
    "WeeklyMissionsModel", 
    "WeeklyQuestUIDataPacker", 
    "absolute_import", 
    "addSpecialConditions", 
    "args2params", 
    "datetime", 
    "decorators", 
    "dependency", 
    "findFirstConditionModel", 
    "getWeeklyMissionsBonusPacker", 
    "getWeeklyRerollTimeout", 
    "markQuestProgressAsViewed", 
    "packQuestBonusModel", 
    "packQuestBonusModelAndTooltipData", 
    "sys", 
    "time_utils", 
    "typing", 
    "viewvalues", 
    "visitEventsGUI", 
    "weeklyBonusSortKey", 
    "weekly_quests"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onNotification"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.SimpleNotifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier._onNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getBonus", 
    "getBonusType", 
    "getDescription", 
    "getDescriptionCount", 
    "getHeaderCount", 
    "getHeaderText", 
    "setBonus", 
    "setDescription", 
    "setDescriptionCount", 
    "setHeaderCount", 
    "setHeaderText"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getDescriptionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setDescriptionCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Configs"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Cumulativable__getCurrentBattleProgDiff", 
    "_Cumulativable__getProgDiff", 
    "_Cumulativable__isProgressCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_parseProgress", 
    "getBonusData", 
    "getKey", 
    "getProgressPerGroup", 
    "getTotalValue", 
    "getUserString"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__getCurrentBattleProgDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curProg, prevProg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__getProgDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curProg, prevProg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._parseProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curProgData, prevProgData, isCurrentProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getProgressPerGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_WeeklyMissions__createWeeklyMissionModel", 
    "_WeeklyMissions__fillWeeklyMissions", 
    "_WeeklyMissions__getCountdown", 
    "_WeeklyMissions__getCountdownF", 
    "_WeeklyMissions__getProgressFromQuest", 
    "_WeeklyMissions__getQuestData", 
    "_WeeklyMissions__getRerollCountdown", 
    "_WeeklyMissions__onReRoll", 
    "_WeeklyMissions__onSyncCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_firstWeekDay", 
    "_getEvents", 
    "_getTooltipData", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onRerollTimerEnd", 
    "_onServerSettingsChanged", 
    "_setRerollInProgress", 
    "_updateCountdownsUntilNextReroll", 
    "_updateModel", 
    "createToolTip", 
    "createToolTipContent", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__createWeeklyMissionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, weeklyQuest, questInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__fillWeeklyMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, questData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getCountdownF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getProgressFromQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, conditionModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getQuestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, weeklyQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getRerollCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__onReRoll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._firstWeekDay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._markQuestsAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onRerollTimerEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Timers and Scheduling

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._setRerollInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, questId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._updateCountdownsUntilNextReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getMissionsList", 
    "getMissionsListType", 
    "getUpdateWeekDay", 
    "onReroll", 
    "setMissionsList", 
    "setUpdateWeekDay"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getMissionsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getMissionsListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getUpdateWeekDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.setMissionsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.setUpdateWeekDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.addSpecialConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, commonCondition, specialConditionIds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.findFirstConditionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (root)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.getWeeklyMissionsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.getWeeklyRerollTimeout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Timers and Scheduling

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.markQuestProgressAsViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.packQuestBonusModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.packQuestBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.visitEventsGUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (events)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.weeklyBonusSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions - **IMPORTS** -> gui.server_events.weekly_quests (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onRerollTimerEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._updateCountdownsUntilNextReroll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._setRerollInProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__createWeeklyMissionModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__fillWeeklyMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getRerollCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getProgressFromQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__onReRoll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getQuestData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getCountdownF (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._firstWeekDay (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.isoformat (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.ctime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.replace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.utctimetuple (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.utcoffset (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.utcnow (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.date (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.now (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.dst (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.astimezone (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.strptime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.fromtimestamp (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.utcfromtimestamp (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.combine (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.timetuple (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.time (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.timetz (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime.tzname (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setHeaderCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getHeaderText (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getDescriptionCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getBonusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setHeaderText (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setDescriptionCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications.SimpleNotifier (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier._onNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getProgressPerGroup (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getUserString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getBonusData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getTotalValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__getProgDiff (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__isProgressCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__getCurrentBattleProgDiff (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._parseProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker.pack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.setUpdateWeekDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.setMissionsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getMissionsListType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getMissionsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getUpdateWeekDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Configs - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Configs._member_type_ (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)