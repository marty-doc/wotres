# comp7_light.messenger.formatters.service_channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.messenger.formatters.service_channel
- **Objects:** 149
- **Updated:** 2026-12-02 10:58:47

## Objects

### comp7_light.messenger.formatters.service_channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/messenger/formatters/service_channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BattleResultsFormatter", 
    "Comp7LightBattleResultsFormatter", 
    "Comp7LightProgressionAchievesFormatter", 
    "Comp7LightProgressionLockButtonDecorator", 
    "Comp7LightProgressionSystemMessageFormatter", 
    "IComp7LightController", 
    "IEventsCache", 
    "MessageData", 
    "QuestAchievesFormatter", 
    "R", 
    "SCENARIO_RESULT", 
    "ServiceChannelFormatter", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "parseTokenBonusCount"
  ]
}

**Additional Topics:** Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter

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

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuestIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, credit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, credits_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleNames, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Vehicles

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, arenaType, arenaCreateTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detailedRewards, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7LightBattleResultsFormatter__comp7LightController", 
    "_Comp7LightBattleResultsFormatter__eventsCache", 
    "_Comp7LightBattleResultsFormatter__getProgressionTokenBonus", 
    "_Comp7LightBattleResultsFormatter__makeProgressionPointsString", 
    "_battleResultKeys", 
    "_prepareFormatData"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._Comp7LightBattleResultsFormatter__getProgressionTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._Comp7LightBattleResultsFormatter__makeProgressionPointsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._prepareFormatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter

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

**Additional Topics:** Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7LightProgressionLockButtonDecorator__update", 
    "_Comp7LightProgressionLockButtonDecorator__updateEntityButtons", 
    "_comp7LightProgressionController", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Progression and Economy, Python API and Object Model

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator"
}

**Additional Topics:** Progression and Economy, Python API and Object Model, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7LightProgressionSystemMessageFormatter__TEMPLATE", 
    "_format", 
    "_formatSingleStageCompletion", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Platform and System Integration, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter"
}

**Additional Topics:** Platform and System Integration, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter._formatSingleStageCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, stageInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter"
}

**Additional Topics:** Platform and System Integration, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter"
}

**Additional Topics:** Platform and System Integration, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### comp7_light.messenger.formatters.service_channel.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### comp7_light.messenger.formatters.service_channel.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Store and Purchases, Vehicles

### comp7_light.messenger.formatters.service_channel.IEventsCache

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

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication, Store and Purchases

### comp7_light.messenger.formatters.service_channel.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.MessageData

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

### comp7_light.messenger.formatters.service_channel.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### comp7_light.messenger.formatters.service_channel.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### comp7_light.messenger.formatters.service_channel.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### comp7_light.messenger.formatters.service_channel.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### comp7_light.messenger.formatters.service_channel.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter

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

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.R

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

### comp7_light.messenger.formatters.service_channel.SCENARIO_RESULT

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

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter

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

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.messenger.formatters.service_channel.parseTokenBonusCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, tokenName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- comp7_light.messenger.formatters.service_channel.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.messenger.formatters.service_channel.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getGroups (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.messenger.formatters.service_channel.IEventsCache.prefetcher (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.fini (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.messenger.formatters.service_channel.IEventsCache.questsProgress (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getCompensation (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.messenger.formatters.service_channel.IEventsCache.isStarted (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.start (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.messenger.formatters.service_channel.IEventsCache.waitForSync (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.stop (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.init (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.clear (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getRentAction (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getEvents (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getActions (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.update (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getItemAction (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter.format (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter._format (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter._formatSingleStageCompletion (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.messenger.formatters.service_channel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._Comp7LightBattleResultsFormatter__getProgressionTokenBonus (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._Comp7LightBattleResultsFormatter__makeProgressionPointsString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter.format (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter.isNotify (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._make (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__update (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator.clear (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> comp7_light.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> comp7_light.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> comp7_light.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)