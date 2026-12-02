# comp7.gui.game_control.award_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/comp7.gui.game_control.award_controller
- **Objects:** 128
- **Updated:** 2026-12-02 10:58:04

## Objects

### comp7.gui.game_control.award_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/game_control/award_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ArenaType", 
    "COMP7_YEARLY_REWARD_TOKEN", 
    "Comp7InvoiceRewardHandler", 
    "Comp7PunishWindowHandler", 
    "Comp7QuestRewardHandler", 
    "Comp7QuestType", 
    "FAIRPLAY_EXCLUDED_ARENA_BONUS_TYPES", 
    "IComp7Controller", 
    "IComp7ShopController", 
    "INVOICE_ASSET", 
    "MultiTypeServiceChannelHandler", 
    "PENALTY_TYPES", 
    "PunishWindowHandler", 
    "R", 
    "SYS_MESSAGE_TYPE", 
    "ServiceChannelHandler", 
    "TimeFormatter", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "comp7_events", 
    "dependency", 
    "getComp7QuestType", 
    "getFairplayViolationLocale", 
    "getPenaltyTypeAndViolationName", 
    "getRequiredTokensCountToComplete", 
    "getTillTimeByResource", 
    "isComp7VisibleQuest", 
    "logging", 
    "parseComp7RanksQuestID", 
    "qualificationQuestIDBySeasonNumber", 
    "showComp7BanWindow", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.COMP7_YEARLY_REWARD_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7_6_yearly_reward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7InvoiceRewardHandler__RETRY_TIMES", 
    "_Comp7InvoiceRewardHandler__comp7Ctrl", 
    "_Comp7InvoiceRewardHandler__onEntitlementsUpdateFailed", 
    "_Comp7InvoiceRewardHandler__onEntitlementsUpdated", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._Comp7InvoiceRewardHandler__onEntitlementsUpdateFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._Comp7InvoiceRewardHandler__onEntitlementsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.award_controller.Comp7PunishWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_showAward", 
    "channelType"
  ], 
  "bases": [
    "gui.game_control.AwardController.PunishWindowHandler"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7.gui.game_control.award_controller.Comp7PunishWindowHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7.gui.game_control.award_controller.Comp7PunishWindowHandler.channelType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.Comp7PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_Comp7QuestRewardHandler__comp7Ctrl", 
    "_Comp7QuestRewardHandler__comp7ShopCtrl", 
    "_Comp7QuestRewardHandler__getComp7CompletedQuests", 
    "_Comp7QuestRewardHandler__getRanksQuestSortKey", 
    "_Comp7QuestRewardHandler__getTokensQuestSortKey", 
    "_Comp7QuestRewardHandler__onEventCacheSyncCompleted", 
    "_Comp7QuestRewardHandler__showAward", 
    "_showAward", 
    "fini"
  ], 
  "bases": [
    "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getComp7CompletedQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getRanksQuestSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getTokensQuestSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__onEventCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.Comp7QuestRewardHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.Comp7QuestType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVITY", 
    "PERIODIC", 
    "RANKS", 
    "TOKENS", 
    "WEEKLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isVisible"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.Comp7QuestType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.Comp7QuestType.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.Comp7QuestType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### comp7.gui.game_control.award_controller.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7.gui.game_control.award_controller.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.game_control.award_controller.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.game_control.award_controller.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.game_control.award_controller.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.game_control.award_controller.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### comp7.gui.game_control.award_controller.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.game_control.award_controller.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.game_control.award_controller.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.game_control.award_controller.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### comp7.gui.game_control.award_controller.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.game_control.award_controller.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7.gui.game_control.award_controller.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.award_controller.IComp7ShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.award_controller.IComp7ShopController.buyProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7ShopController.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7ShopController.hasNewDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.award_controller.IComp7ShopController.hasNewProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.IComp7ShopController.isShopEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.award_controller.IComp7ShopController.validateCachedProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Security and Validation

### comp7.gui.game_control.award_controller.INVOICE_ASSET

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BPCOIN", 
    "CREDITS", 
    "CRYSTAL", 
    "DATA", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FORT_RESOURCE", 
    "FREE_XP", 
    "GOLD", 
    "PREMIUM", 
    "PURCHASE"
  ], 
  "bases": []
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.award_controller.PENALTY_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BAN", 
    "PENALTY", 
    "WARNING", 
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

### comp7.gui.game_control.award_controller.PENALTY_TYPES._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.PENALTY_TYPES"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.PunishWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PunishWindowHandler__notificationMgr", 
    "_showAward", 
    "_showBanWindow", 
    "_showPenaltyWindow", 
    "_showWarningWindow", 
    "channelType"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7.gui.game_control.award_controller.PunishWindowHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7.gui.game_control.award_controller.PunishWindowHandler._showBanWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaTimeStr, banDurationStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7.gui.game_control.award_controller.PunishWindowHandler._showPenaltyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7.gui.game_control.award_controller.PunishWindowHandler._showWarningWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### comp7.gui.game_control.award_controller.PunishWindowHandler.channelType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.award_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7.gui.game_control.award_controller.R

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

### comp7.gui.game_control.award_controller.ServiceChannelHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_needToShowAward", 
    "eventsCache", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.game_control.AwardController.AwardHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.award_controller.ServiceChannelHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.award_controller.ServiceChannelHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.award_controller.ServiceChannelHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.award_controller.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### comp7.gui.game_control.award_controller.getComp7QuestType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.getFairplayViolationLocale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (violationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### comp7.gui.game_control.award_controller.getPenaltyTypeAndViolationName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fairplayViolations, banDuration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.getRequiredTokensCountToComplete

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.game_control.award_controller.getTillTimeByResource

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### comp7.gui.game_control.award_controller.isComp7VisibleQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.parseComp7RanksQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.qualificationQuestIDBySeasonNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.game_control.award_controller.showComp7BanWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- comp7.gui.game_control.award_controller.IComp7ShopController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.award_controller.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7ShopController - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.gui.game_control.award_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.game_control.award_controller.Comp7QuestType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.award_controller.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7QuestType._member_type_ (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.gui.game_control.award_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.game_control.award_controller.Comp7PunishWindowHandler - **INHERITS** -> gui.game_control.AwardController.PunishWindowHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.Comp7PunishWindowHandler - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.Comp7PunishWindowHandler.channelType (Runtime property descriptor)
- comp7.gui.game_control.award_controller.Comp7PunishWindowHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7PunishWindowHandler._showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler._showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.MultiTypeServiceChannelHandler._needToShowAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.PunishWindowHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.PunishWindowHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.PunishWindowHandler._showWarningWindow (Runtime class dictionary)
- comp7.gui.game_control.award_controller.PunishWindowHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.PunishWindowHandler._showBanWindow (Runtime class dictionary)
- comp7.gui.game_control.award_controller.PunishWindowHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.PunishWindowHandler._showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.PunishWindowHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.PunishWindowHandler._showPenaltyWindow (Runtime class dictionary)
- comp7.gui.game_control.award_controller.PunishWindowHandler - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.PunishWindowHandler.channelType (Runtime property descriptor)
- comp7.gui.game_control.award_controller.ServiceChannelHandler - **INHERITS** -> gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.ServiceChannelHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.ServiceChannelHandler.fini (Runtime class dictionary)
- comp7.gui.game_control.award_controller.ServiceChannelHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.ServiceChannelHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.ServiceChannelHandler.init (Runtime class dictionary)
- comp7.gui.game_control.award_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.game_control.award_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.game_control.award_controller.PENALTY_TYPES - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.award_controller.PENALTY_TYPES - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.PENALTY_TYPES._member_type_ (Runtime class dictionary)
- comp7.gui.game_control.award_controller - **IMPORTS** -> comp7.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.game_control.award_controller.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.award_controller.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.award_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.award_controller.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.game_control.award_controller - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- comp7.gui.game_control.award_controller.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller.TimeFormatter - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- comp7.gui.game_control.award_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler - **INHERITS** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getComp7CompletedQuests (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getTokensQuestSortKey (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7QuestRewardHandler.fini (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__onEventCacheSyncCompleted (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7QuestRewardHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7QuestRewardHandler._Comp7QuestRewardHandler__getRanksQuestSortKey (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._Comp7InvoiceRewardHandler__onEntitlementsUpdateFailed (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._showAward (Runtime class dictionary)
- comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler - **DECLARES_METHOD** -> comp7.gui.game_control.award_controller.Comp7InvoiceRewardHandler._Comp7InvoiceRewardHandler__onEntitlementsUpdated (Runtime class dictionary)