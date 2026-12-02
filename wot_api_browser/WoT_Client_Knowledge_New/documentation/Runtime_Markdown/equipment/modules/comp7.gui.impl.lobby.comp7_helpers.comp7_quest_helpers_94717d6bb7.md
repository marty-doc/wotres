# comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers
- **Objects:** 184
- **Updated:** 2026-12-02 10:58:16

## Objects

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_quest_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BattlesCountFormatter", 
    "COMP7_OFFER_PREFIX", 
    "COMP7_OFFER_YEARLY_REWARD_TOKEN_PREFIX", 
    "COMP7_YEARLY_REWARD_TOKEN", 
    "Comp7ParsedQuestID", 
    "Comp7QuestType", 
    "IComp7Controller", 
    "IEventsCache", 
    "IItemsCache", 
    "ItemsCache", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "first", 
    "getComp7OfferWeeklyQuestsRewardTokenPrefix", 
    "getComp7QuestType", 
    "getComp7WeeklyQuestsCompleteToken", 
    "getDefaultMissionsBonusConditionsFormatter", 
    "getDefaultPostBattleCondFormatter", 
    "getDefaultVehicleCondFormatter", 
    "getDescriptionAndProgressFromC11nDecalQuest", 
    "getOwnedWeeklyRewardTokens", 
    "getPeriodicQuestsByDivision", 
    "getRequiredTokensCountToComplete", 
    "hasAvailableOfferTokens", 
    "hasAvailableOfferYearlyRewardGiftTokens", 
    "hasYearlyRewardToken", 
    "isComp7OfferYearlyRewardGiftToken", 
    "isComp7OfferYearlyRewardToken", 
    "isComp7Quest", 
    "isComp7VisibleQuest", 
    "isFirstWeeklyQuest", 
    "isWeeklyRewardClaimable", 
    "isWeeklyRewardClaimed", 
    "logging", 
    "offerWeeklyQuestsRewardTokenPrefixBySeasonNumber", 
    "parseComp7PeriodicQuestID", 
    "parseComp7RanksQuestID", 
    "parseQuestsByDivision", 
    "re", 
    "typing", 
    "viewitems", 
    "weeklyQuestsCompleteTokenName"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.COMP7_OFFER_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:comp7_6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.COMP7_OFFER_YEARLY_REWARD_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:comp7_6_yearly

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.COMP7_YEARLY_REWARD_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7_6_yearly_reward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7ParsedQuestID__questIDMatcher", 
    "extraInfo", 
    "questType", 
    "season"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID._Comp7ParsedQuestID__questIDMatcher

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType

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

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller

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

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache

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

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_ItemsCache__invalidateData", 
    "_ItemsCache__invalidateFullData", 
    "_ItemsCache__pe_onDossiersResync", 
    "_ItemsCache__pe_onInventoryResync", 
    "_ItemsCache__pe_onStatsResync", 
    "_onCenterIsLongDisconnected", 
    "_onResync", 
    "clear", 
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "isSynced", 
    "items", 
    "onDisconnected", 
    "request", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.IItemsCache"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__invalidateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__invalidateFullData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onDossiersResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onStatsResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._onCenterIsLongDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLongDisconnected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._onResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getComp7OfferWeeklyQuestsRewardTokenPrefix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getComp7QuestType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getComp7WeeklyQuestsCompleteToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getDefaultMissionsBonusConditionsFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getDefaultPostBattleCondFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getDefaultVehicleCondFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getDescriptionAndProgressFromC11nDecalQuest

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getOwnedWeeklyRewardTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getPeriodicQuestsByDivision

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Timers and Scheduling

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.getRequiredTokensCountToComplete

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.hasAvailableOfferTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.hasAvailableOfferYearlyRewardGiftTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.hasYearlyRewardToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isComp7OfferYearlyRewardGiftToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isComp7OfferYearlyRewardToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isComp7Quest

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isComp7VisibleQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isFirstWeeklyQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isWeeklyRewardClaimable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.isWeeklyRewardClaimed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.offerWeeklyQuestsRewardTokenPrefixBySeasonNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.parseComp7PeriodicQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Timers and Scheduling

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.parseComp7RanksQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.parseQuestsByDivision

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests, parser, questType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.weeklyQuestsCompleteTokenName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

## Relationships

- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter - **INHERITS** -> gui.server_events.cond_formatters.bonus._CumulativeResultFormatter (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter._getIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.BattlesCountFormatter._getDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7ParsedQuestID._Comp7ParsedQuestID__questIDMatcher (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.start (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **INHERITS** -> skeletons.gui.shared.IItemsCache (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onStatsResync (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__invalidateFullData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onInventoryResync (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__invalidateData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._onResync (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.request (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._ItemsCache__pe_onDossiersResync (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.isSynced (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.ItemsCache._onCenterIsLongDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers - **IMPORTS** -> re (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers.Comp7QuestType.isVisible (Runtime class dictionary)