# grinch.messenger.formatters.service_channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.messenger.formatters.service_channel
- **Objects:** 81
- **Updated:** 2026-12-02 11:00:32

## Objects

### grinch.messenger.formatters.service_channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/messenger/formatters/service_channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BattleResultsFormatter", 
    "EventStates", 
    "GrinchBattleResultsFormatter", 
    "GrinchCongratulationsMessageFormatter", 
    "GrinchEventStateMessageFormatter", 
    "IGrinchProgressionController", 
    "MessageData", 
    "R", 
    "ServiceChannelFormatter", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "logging"
  ]
}

**Additional Topics:** Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter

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

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuestIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, credit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, credits_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleNames, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Vehicles

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, arenaType, arenaCreateTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detailedRewards, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.BattleResultsFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### grinch.messenger.formatters.service_channel.EventStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLES_FINISH", 
    "ENDED", 
    "RESUME", 
    "START", 
    "SUSPEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.messenger.formatters.service_channel.EventStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.EventStates"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchBattleResultsFormatter__makeTotalPointsString", 
    "_prepareFormatData"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter._GrinchBattleResultsFormatter__makeTotalPointsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter._prepareFormatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchCongratulationsMessageFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter"
}

**Additional Topics:** Social Features and Communication

### grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GrinchEventStateMessageFormatter__TEMPLATES", 
    "_grinchProgressionCtrl", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication, Vehicles

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.service_channel.MessageData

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

### grinch.messenger.formatters.service_channel.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### grinch.messenger.formatters.service_channel.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### grinch.messenger.formatters.service_channel.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### grinch.messenger.formatters.service_channel.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### grinch.messenger.formatters.service_channel.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### grinch.messenger.formatters.service_channel.R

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

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.messenger.formatters.service_channel._logger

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

## Relationships

- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.token (Runtime property descriptor)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch.messenger.formatters.service_channel - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter._GrinchBattleResultsFormatter__makeTotalPointsString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- grinch.messenger.formatters.service_channel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.messenger.formatters.service_channel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.messenger.formatters.service_channel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter.isNotify (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> grinch.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- grinch.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> grinch.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- grinch.messenger.formatters.service_channel.EventStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.EventStates - **DECLARES_METHOD** -> grinch.messenger.formatters.service_channel.EventStates._member_type_ (Runtime class dictionary)