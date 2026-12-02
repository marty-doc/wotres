# fun_random.messenger.formatters.battle_results_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.messenger.formatters.battle_results_formatters
- **Objects:** 49
- **Updated:** 2026-12-02 10:59:54

## Objects

### fun_random.messenger.formatters.battle_results_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/messenger/formatters/battle_results_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleResultsFormatter", 
    "FunBattleResultsFormatter", 
    "FunRandomBattleResultsSubFormatter", 
    "MessageData", 
    "WaitItemsSyncFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "collectBattleResultsMessageSubFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuestIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, credit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, credits_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleNames, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._formatMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, arenaType, arenaCreateTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getAdditionalBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detailedRewards, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getBattleResultsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getBattleTypeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getFairplayData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._prepareFormatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.FunRandomBattleResultsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.MessageData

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.battle_results_formatters.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_WaitItemsSyncFormatter__onSyncCompleted", 
    "_WaitItemsSyncFormatter__registerHandler", 
    "_WaitItemsSyncFormatter__unregisterHandler", 
    "_itemsCache", 
    "_waitForSyncItems", 
    "isAsync"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._waitForSyncItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### fun_random.messenger.formatters.battle_results_formatters.collectBattleResultsMessageSubFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter.isAsync (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._waitForSyncItems (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter.isNotify (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.FunRandomBattleResultsSubFormatter - **INHERITS** -> messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.battle_results_formatters.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.messenger.formatters.battle_results_formatters.MessageData - **DECLARES_PROPERTY** -> fun_random.messenger.formatters.battle_results_formatters.MessageData.settings (Runtime property descriptor)
- fun_random.messenger.formatters.battle_results_formatters.MessageData - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.MessageData._make (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.MessageData - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.MessageData._replace (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.MessageData - **DECLARES_METHOD** -> fun_random.messenger.formatters.battle_results_formatters.MessageData._asdict (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.MessageData - **DECLARES_PROPERTY** -> fun_random.messenger.formatters.battle_results_formatters.MessageData.data (Runtime property descriptor)