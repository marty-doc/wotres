# comp7.messenger.formatters.service_channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.messenger.formatters.service_channel
- **Objects:** 148
- **Updated:** 2026-12-02 10:58:28

## Objects

### comp7.messenger.formatters.service_channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/messenger/formatters/service_channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "ARENA_GUI_TYPE", 
    "BattleResultsFormatter", 
    "BigWorld", 
    "Comp7BattleQuestsFormatter", 
    "Comp7BattleResultsFormatter", 
    "Comp7QualificationRewardsFormatter", 
    "Comp7QuestType", 
    "FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA", 
    "IComp7Controller", 
    "MessageData", 
    "QuestAchievesFormatter", 
    "R", 
    "RECORD_DB_IDS", 
    "SCENARIO_RESULT", 
    "TimeFormatter", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "chain", 
    "dependency", 
    "g_settings", 
    "getComp7QuestType", 
    "isComp7Quest", 
    "logging", 
    "time_utils"
  ]
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.ACHIEVEMENT_BLOCK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7", 
    "COMP7_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_BattleResultsFormatter__BRResultKeys", 
    "_BattleResultsFormatter__FLResultsKeys", 
    "_BattleResultsFormatter__MTResultKeys", 
    "_BattleResultsFormatter__StPatrickKeys", 
    "_BattleResultsFormatter__battleRoyaleController", 
    "_BattleResultsFormatter__battleRoyaleProgressionCtrl", 
    "_BattleResultsFormatter__eventsCache", 
    "_BattleResultsFormatter__getBrProgressionTokenQuestBonus", 
    "_BattleResultsFormatter__getCoinsQuestBonus", 
    "_BattleResultsFormatter__getRestBonusXPFactor", 
    "_BattleResultsFormatter__goldTemplateKey", 
    "_BattleResultsFormatter__lobbyContext", 
    "_BattleResultsFormatter__makeAchievementsAndBadgesStrings", 
    "_BattleResultsFormatter__makeBRCoinString", 
    "_BattleResultsFormatter__makeBRProgressionTokenString", 
    "_BattleResultsFormatter__makeBattlePassProgressionString", 
    "_BattleResultsFormatter__makeCommendationsString", 
    "_BattleResultsFormatter__makeCreditsExString", 
    "_BattleResultsFormatter__makeCurrencyString", 
    "_BattleResultsFormatter__makeFLModifierString", 
    "_BattleResultsFormatter__makeGoldString", 
    "_BattleResultsFormatter__makeMapsTrainingMsgCtx", 
    "_BattleResultsFormatter__makeMapsTrainingRewardsMsg", 
    "_BattleResultsFormatter__makePiggyBankString", 
    "_BattleResultsFormatter__makeQuestsAchieve", 
    "_BattleResultsFormatter__makeRankedBonusString", 
    "_BattleResultsFormatter__makeRankedFlowStrings", 
    "_BattleResultsFormatter__makeSTPCoinString", 
    "_BattleResultsFormatter__makeVehicleLockString", 
    "_BattleResultsFormatter__makeXpExString", 
    "_BattleResultsFormatter__questsTemplateKey", 
    "_BattleResultsFormatter__rankedController", 
    "_BattleResultsFormatter__restBonusCtrl", 
    "_battleResultKeys", 
    "_formatMessages", 
    "_getAdditionalBonusValue", 
    "_getBattleResultsKey", 
    "_getBattleTypeDescr", 
    "_getFairplayData", 
    "_prepareFormatData", 
    "format", 
    "isNotify"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuestIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, credit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, credits_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleNames, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Vehicles

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, arenaType, arenaCreateTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detailedRewards, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.BattleResultsFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7BattleQuestsFormatter__comp7Ctrl", 
    "_Comp7BattleQuestsFormatter__formatTokensReward", 
    "_Comp7BattleQuestsFormatter__formatWeeklyReward", 
    "_Comp7BattleQuestsFormatter__getComp7Quests", 
    "_Comp7BattleQuestsFormatter__getDossierPopUps", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__formatTokensReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__formatWeeklyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (message, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__getComp7Quests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__getDossierPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dossierData, popUpRecords)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7BattleResultsFormatter__COMP7QualificationResultsKeys", 
    "_Comp7BattleResultsFormatter__COMP7SeasonResultsKeys", 
    "_Comp7BattleResultsFormatter__comp7Controller", 
    "_Comp7BattleResultsFormatter__makeComp7SeasonMsgCtx", 
    "_Comp7BattleResultsFormatter__makeTournamentComp7SeasonMsgCtx", 
    "_formatMessages", 
    "_getFairplayData", 
    "_prepareFormatData"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._Comp7BattleResultsFormatter__makeComp7SeasonMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._Comp7BattleResultsFormatter__makeTournamentComp7SeasonMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._formatMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, arenaType, arenaCreateTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._getFairplayData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._prepareFormatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter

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

**Additional Topics:** Crew and Skills, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter"
}

**Additional Topics:** Crew and Skills, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7QuestType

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

### comp7.messenger.formatters.service_channel.Comp7QuestType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7QuestType"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.Comp7QuestType.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.Comp7QuestType"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_TIME", 
    "ARENA_TYPE_ID", 
    "BAN_DURATION", 
    "COMP7_IS_QUALIFICATION", 
    "COMP7_PENALTY", 
    "IS_AFK_VIOLATION", 
    "PENALTY_TYPE", 
    "PUNISHMENT_REASON"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller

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

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### comp7.messenger.formatters.service_channel.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### comp7.messenger.formatters.service_channel.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### comp7.messenger.formatters.service_channel.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Platform and System Integration, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### comp7.messenger.formatters.service_channel.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### comp7.messenger.formatters.service_channel.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Store and Purchases

### comp7.messenger.formatters.service_channel.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7.messenger.formatters.service_channel.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### comp7.messenger.formatters.service_channel.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### comp7.messenger.formatters.service_channel.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.IComp7Controller"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Store and Purchases, Vehicles

### comp7.messenger.formatters.service_channel.MessageData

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

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.messenger.formatters.service_channel.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication

### comp7.messenger.formatters.service_channel.SCENARIO_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LOSE", 
    "PARTIAL", 
    "WIN"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter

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

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel._logger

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

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### comp7.messenger.formatters.service_channel.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.chain"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.messenger.formatters.service_channel.chain"
}

**Additional Topics:** Social Features and Communication

### comp7.messenger.formatters.service_channel.getComp7QuestType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7.messenger.formatters.service_channel.isComp7Quest

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

## Relationships

- comp7.messenger.formatters.service_channel.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.chain - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.chain.from_iterable (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.chain - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.chain.next (Runtime class dictionary)
- comp7.messenger.formatters.service_channel - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- comp7.messenger.formatters.service_channel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.messenger.formatters.service_channel.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.messenger.formatters.service_channel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.messenger.formatters.service_channel.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.subModes (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.rating (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.bans (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.isElite (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.progression (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.IComp7Controller - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.messenger.formatters.service_channel - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._formatMessages (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._Comp7BattleResultsFormatter__makeTournamentComp7SeasonMsgCtx (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7BattleResultsFormatter._Comp7BattleResultsFormatter__makeComp7SeasonMsgCtx (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__formatWeeklyReward (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__getDossierPopUps (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__getComp7Quests (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter.format (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7BattleQuestsFormatter._Comp7BattleQuestsFormatter__formatTokensReward (Runtime class dictionary)
- comp7.messenger.formatters.service_channel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter.format (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter.isNotify (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- comp7.messenger.formatters.service_channel - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- comp7.messenger.formatters.service_channel.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7QuestType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.Comp7QuestType - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7QuestType._member_type_ (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7QuestType - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.Comp7QualificationRewardsFormatter.formatQuestAchieves (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- comp7.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> comp7.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- comp7.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> comp7.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)