# last_stand.messenger.formatters.service_channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.messenger.formatters.service_channel
- **Objects:** 77
- **Updated:** 2026-12-02 11:21:38

## Objects

### last_stand.messenger.formatters.service_channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/messenger/formatters/service_channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "AUTO_MAINTENANCE_RESULT", 
    "AUTO_MAINTENANCE_TYPE", 
    "ArtefactsSettings", 
    "AutoMaintenanceFormatter", 
    "BADGES_BLOCK", 
    "BattleResultsFormatter", 
    "Currency", 
    "DB_ID_TO_RECORD", 
    "IGNORED_BY_BATTLE_RESULTS", 
    "LSAutoMaintenanceFormatter", 
    "LSBattleResultsFormatter", 
    "LSProgressPointsFormatter", 
    "MessageData", 
    "ProgressPointsSettings", 
    "R", 
    "ServiceChannelFormatter", 
    "_getRaresAchievementsStrings", 
    "absolute_import", 
    "backport", 
    "g_settings", 
    "getAchievementFactory", 
    "getBWFormatter", 
    "text_styles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.ACHIEVEMENT_BLOCK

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

### last_stand.messenger.formatters.service_channel.AUTO_MAINTENANCE_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BUY_NOT_AUTO_EQUIP", 
    "DISABLED_OPTION", 
    "NOT_ENOUGH_ASSETS", 
    "NOT_PERFORMED", 
    "OK", 
    "RENT_IS_ALMOST_OVER", 
    "RENT_IS_OVER"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.AUTO_MAINTENANCE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "EQUIP", 
    "EQUIP_BOOSTER", 
    "LOAD_AMMO", 
    "REPAIR"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.ArtefactsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ARTEFACT", 
    "QUEST_PREFIX", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AutoMaintenanceFormatter__currencyTemplates", 
    "_AutoMaintenanceFormatter__messages", 
    "_AutoMaintenanceFormatter__serviceChannelMessages", 
    "_getTemplateByCurrency", 
    "_overriddenMessages", 
    "format", 
    "isNotify", 
    "itemsCache"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter._AutoMaintenanceFormatter__serviceChannelMessages

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter"
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication

### last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter._getTemplateByCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter"
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BADGES_BLOCK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

playerBadges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter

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

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuestIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, credit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, credits_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleNames, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Vehicles

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, arenaType, arenaCreateTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detailedRewards, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### last_stand.messenger.formatters.service_channel.Currency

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

**Additional Topics:** Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.Currency"
}

**Additional Topics:** Localization and Text, Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.Currency"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.Currency"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSAutoMaintenanceFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_overriddenMessages"
  ], 
  "bases": [
    "messenger.formatters.service_channel.AutoMaintenanceFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "R_SERVICE_CHANNEL_MESSAGES", 
    "_LSBattleResultsFormatter__makeAchievementsAndBadgesStrings", 
    "_LSBattleResultsFormatter__makeArtefactString", 
    "_LSBattleResultsFormatter__makeBattleResultString", 
    "_battleResultKeys", 
    "_getBattleTypeDescr", 
    "_getDifficultyLevel", 
    "_getTemplateName", 
    "_prepareFormatData"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter.R_SERVICE_CHANNEL_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Resources and Configuration, Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeAchievementsAndBadgesStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeArtefactString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefacts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeBattleResultString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lsPhase, lsPhasesCount, isWinner, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getBattleTypeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getTemplateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._prepareFormatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_MSG_KEY", 
    "_getMessage", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAdded, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter"
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter"
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.MessageData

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

### last_stand.messenger.formatters.service_channel.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand.messenger.formatters.service_channel.ProgressPointsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand.messenger.formatters.service_channel.R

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

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter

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

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### last_stand.messenger.formatters.service_channel._getRaresAchievementsStrings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.getAchievementFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### last_stand.messenger.formatters.service_channel.getBWFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### last_stand.messenger.formatters.service_channel.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### last_stand.messenger.formatters.service_channel.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- last_stand.messenger.formatters.service_channel.LSAutoMaintenanceFormatter - **INHERITS** -> messenger.formatters.service_channel.AutoMaintenanceFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeArtefactString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getTemplateName (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter.R_SERVICE_CHANNEL_MESSAGES (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getDifficultyLevel (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeBattleResultString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter._getMessage (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter.format (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.ProgressPointsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.ArtefactsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter._getTemplateByCurrency (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter.format (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter._AutoMaintenanceFormatter__serviceChannelMessages (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter.isNotify (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.Currency - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.Currency.currencyExternalName (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.Currency - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.Currency.currencyInternalName (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.Currency - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.Currency.convertExternal (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter.format (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter.isNotify (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- last_stand.messenger.formatters.service_channel.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> last_stand.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- last_stand.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> last_stand.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> last_stand.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)