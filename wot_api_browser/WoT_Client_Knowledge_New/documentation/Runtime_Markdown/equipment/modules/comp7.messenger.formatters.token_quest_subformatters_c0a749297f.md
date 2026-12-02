# comp7.messenger.formatters.token_quest_subformatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.messenger.formatters.token_quest_subformatters
- **Objects:** 101
- **Updated:** 2026-12-02 10:58:28

## Objects

### comp7.messenger.formatters.token_quest_subformatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/messenger/formatters/token_quest_subformatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Comp7QualificationRewardsFormatter", 
    "Comp7QuestType", 
    "Comp7RewardsFormatter", 
    "IComp7Controller", 
    "MessageData", 
    "R", 
    "SyncTokenQuestsSubFormatter", 
    "TimeFormatter", 
    "absolute_import", 
    "backport", 
    "comp7_i18n_helpers", 
    "comp7_quest_helpers", 
    "comp7_shared", 
    "dependency", 
    "g_settings", 
    "getMergedBonusesFromDicts", 
    "qualificationQuestIDBySeasonNumber", 
    "time_utils"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BULLET", 
    "_SEPARATOR", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Crew and Skills, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter"
}

**Additional Topics:** Crew and Skills, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType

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

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_Comp7RewardsFormatter__PERIODIC_REWARD_MESSAGE_TEMPLATE", 
    "_Comp7RewardsFormatter__QUALIFICATION_REWARD_MESSAGE_TEMPLATE", 
    "_Comp7RewardsFormatter__RANK_NAME_KEYS", 
    "_Comp7RewardsFormatter__REGULAR_REWARD_MESSAGE_TEMPLATE", 
    "_Comp7RewardsFormatter__R_SYS_MESSAGES", 
    "_Comp7RewardsFormatter__comp7Ctrl", 
    "_Comp7RewardsFormatter__formatPeriodicRewardMessage", 
    "_Comp7RewardsFormatter__formatQualificationRewardMessage", 
    "_Comp7RewardsFormatter__formatRegularMessage", 
    "_Comp7RewardsFormatter__formatRegularRewardMessage", 
    "_Comp7RewardsFormatter__formatTokensRewardMessage", 
    "_Comp7RewardsFormatter__getQualificationQuestID", 
    "_Comp7RewardsFormatter__getQualificationRanks", 
    "_Comp7RewardsFormatter__getRankName", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__R_SYS_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

**Additional Topics:** XML and Game Configuration, Missions and Objectives, Progression and Economy, Resources and Configuration

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatPeriodicRewardMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

**Additional Topics:** Crew and Skills, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatQualificationRewardMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, questIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

**Additional Topics:** Crew and Skills, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatRegularMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, rewardsData, rewardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatRegularRewardMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatTokensRewardMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getQualificationQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

**Additional Topics:** Crew and Skills, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getQualificationRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

**Additional Topics:** Crew and Skills, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getRankName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller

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

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Resources and Configuration, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication, Vehicles

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication, Vehicles

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication, Vehicles

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Missions and Objectives, Platform and System Integration

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication, Vehicles

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication, Vehicles

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Missions and Objectives

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Missions and Objectives

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Missions and Objectives, Store and Purchases

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication, Vehicles

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication, Vehicles

### comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.IComp7Controller"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication, Store and Purchases

### comp7.messenger.formatters.token_quest_subformatters.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.messenger.formatters.token_quest_subformatters.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.messenger.formatters.token_quest_subformatters.R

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

**Additional Topics:** XML and Game Configuration, Missions and Objectives, Resources and Configuration, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter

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

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.token_quest_subformatters.TimeFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.getMergedBonusesFromDicts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusesList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.token_quest_subformatters.qualificationQuestIDBySeasonNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Missions and Objectives, Social Features and Communication

## Relationships

- comp7.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter.format (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__R_SYS_MESSAGES (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatRegularRewardMessage (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatQualificationRewardMessage (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatPeriodicRewardMessage (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getRankName (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getQualificationRanks (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatRegularMessage (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__getQualificationQuestID (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7RewardsFormatter._Comp7RewardsFormatter__formatTokensRewardMessage (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers (Runtime module namespace reference)
- comp7.messenger.formatters.token_quest_subformatters - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.messenger.formatters.token_quest_subformatters - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- comp7.messenger.formatters.token_quest_subformatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.messenger.formatters.token_quest_subformatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.subModes (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.rating (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.bans (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isElite (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.progression (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType._member_type_ (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_quest_helpers (Runtime module namespace reference)
- comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.Comp7QualificationRewardsFormatter.formatQuestAchieves (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- comp7.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> comp7.messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- comp7.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> comp7.messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)