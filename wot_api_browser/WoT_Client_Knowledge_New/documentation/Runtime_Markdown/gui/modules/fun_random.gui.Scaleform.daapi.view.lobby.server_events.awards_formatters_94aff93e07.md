# fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters
- **Objects:** 61
- **Updated:** 2026-12-02 10:59:20

## Objects

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AwardsPacker", 
    "CurtailingAwardsComposer", 
    "FunAssetPacksMixin", 
    "FunCurtailingAwardsComposer", 
    "FunRandomLootBoxFormatter", 
    "FunRandomLootBoxTypes", 
    "FunRandomRewardLootBoxFormatter", 
    "PREMIUM_ENTITLEMENTS", 
    "TokenBonusFormatter", 
    "UniversalPremiumDaysBonusFormatter", 
    "absolute_import", 
    "backport", 
    "formatShortData", 
    "getFunAwardsPacker", 
    "getFunFormatterMap", 
    "getFunSpecialFormatterMap", 
    "getMissionsDefaultFormatterMap", 
    "sortTokenFunc", 
    "viewvalues"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AWARDS_SIZES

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

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format", 
    "getFormatters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker._getBonusFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.getFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getShortBonusesData", 
    "_isMergeAllow", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses", 
    "getShortBonusesData"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._isMergeAllow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packMergedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer.getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getShortBonusesData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer._getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_format", 
    "_getIconPath", 
    "_getLootboxIcon", 
    "_getLootboxUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rarity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getLootboxIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBox, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getLootboxUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBox)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "LEGENDARY", 
    "ORDERED", 
    "ORDINARY", 
    "RARE", 
    "UNUSUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getIconPath"
  ], 
  "bases": [
    "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter._getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rarity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.PREMIUM_ENTITLEMENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_TokenBonusFormatter__getBRProgressionTooltip", 
    "_TokenBonusFormatter__getBonusFactorImages", 
    "_format", 
    "_formatBRComplexToken", 
    "_formatBonusLabel", 
    "_formatBonusToken", 
    "_formatComplexToken", 
    "_formatExchangeRateToken", 
    "_formatLootBoxToken", 
    "_formatPMToken", 
    "_formatResource", 
    "_getFormattedBonus", 
    "_getLootboxIcon", 
    "_getLootboxUserName", 
    "_getTokenImages", 
    "_getUserName", 
    "eventsCache", 
    "getBonusFactorTooltip", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, complexToken, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, complexToken, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatPMToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBox, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBox)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getTokenImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_UniversalPremiumDaysBonusFormatter__PREMIUM_DAYS_ICONS", 
    "_format", 
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.formatShortData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, size)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getFunAwardsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isSpecial=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getFunFormatterMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getFunSpecialFormatterMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getMissionsDefaultFormatterMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.sortTokenFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.getFormatters (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.format (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker._getBonusFormatter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter._format (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter._getImages (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter - **INHERITS** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter._getIconPath (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatPMToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatResource (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getTokenImages (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._format (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter - **INHERITS** -> gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getLootboxUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._format (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getIconPath (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getLootboxIcon (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer - **INHERITS** -> gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)