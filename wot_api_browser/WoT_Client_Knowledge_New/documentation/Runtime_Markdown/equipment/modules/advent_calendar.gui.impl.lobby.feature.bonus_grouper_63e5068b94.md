# advent_calendar.gui.impl.lobby.feature.bonus_grouper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.gui.impl.lobby.feature.bonus_grouper
- **Objects:** 148
- **Updated:** 2026-12-02 10:57:20

## Objects

### advent_calendar.gui.impl.lobby.feature.bonus_grouper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AdventCalendarQuestsBonusGrouper", 
    "Booster", 
    "C11nProgressTokenBonus", 
    "DemountKit", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "IGoodiesCache", 
    "MentoringLicense", 
    "QuestRewardsGroups", 
    "RecertificationForm", 
    "RewardBonusGrouper", 
    "RewardsBonusGroups", 
    "absolute_import", 
    "dependency", 
    "getFlattenedBonuses", 
    "splitBonuses"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AdventCalendarQuestsBonusGrouper__goodiesCache", 
    "_emptyExtractor", 
    "_extractCrewBook", 
    "_extractCrewSkins", 
    "_extractCurrency", 
    "_extractCustomizations", 
    "_extractGoodies", 
    "_extractItems", 
    "_extractTokens", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._emptyExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCrewBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCrewSkins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractGoodies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper.group

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_Booster__buildPrice", 
    "_Booster__epicController", 
    "_Booster__getActiveBoosterTypes", 
    "_Booster__getActiveBoostersByCategory", 
    "_Booster__getActiveResources", 
    "_Booster__readyForEvent", 
    "_isEnoughMoney", 
    "buyPrices", 
    "category", 
    "getBonusDescription", 
    "getBuyPrice", 
    "getDescription", 
    "getExpiryDate", 
    "getExpiryDateStr", 
    "getIsAttainable", 
    "getQualityIcon", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortLeftTimeStr", 
    "getTypeAsString", 
    "inCooldown", 
    "isAvailable", 
    "isEventBooster", 
    "isHidden", 
    "isReadyToActivate", 
    "isReadyToUpdate", 
    "isReadyToUse", 
    "kpi", 
    "longDescriptionSpecial", 
    "mayPurchase", 
    "quality", 
    "sellPrices", 
    "shortDescriptionSpecial"
  ], 
  "bases": [
    "gui.goodies.goodie_items.BoosterUICommon"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__buildPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveBoosterTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveBoostersByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** Resources and Configuration, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__readyForEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** Events and Handlers, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getBonusDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getExpiryDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getExpiryDateStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getIsAttainable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getQualityIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getShortLeftTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getTypeAsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.inCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isEventBooster

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** Events and Handlers, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToActivate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToUse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.quality

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "getBranchID", 
    "getProgressLevel", 
    "getStyleID", 
    "getTokenID", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getBranchID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getProgressLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus"
}

**Additional Topics:** Vehicle Customization, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getTokenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "bigIcon", 
    "demountKitGuiType", 
    "demountKitType", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getIcon", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.bigIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.demountKitGuiType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.demountKitType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.formattedShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getFullNameForResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.iconInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.longDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "bigIcon", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.bigIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.formattedShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getFullNameForResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.iconInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.longDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.QuestRewardsGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BOOSTERS", 
    "CREW_BONUSES_OR_X5", 
    "CURRENCIES_AND_PREMIUM", 
    "CUSTOMIZATIONS", 
    "EXPERIMENTAL_EQUIPMENT_AND_COMPONENTS", 
    "PROGRESSION_REWARDS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.QuestRewardsGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.QuestRewardsGroups"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "bigIcon", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.bigIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.formattedShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getFullNameForResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.iconInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.longDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_emptyExtractor", 
    "_extractCrewBook", 
    "_extractCurrencies", 
    "_extractCurrency", 
    "_extractCustomizations", 
    "_extractGoodies", 
    "_extractItems", 
    "_extractLootBoxes", 
    "_extractProgressionCustomizations", 
    "_extractTman", 
    "_extractTokens", 
    "_goodiesCache", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._emptyExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCrewBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractGoodies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractProgressionCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractTman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper.group

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardsBonusGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_BONUS_5X", 
    "COMPONENTS", 
    "CREDITS", 
    "CREW_BONUSES", 
    "CREW_MEMBER", 
    "DECAL", 
    "EXPERIMENTAL_EQUIPMENT", 
    "FREEXP", 
    "LOOTBOX", 
    "MENTORING_LICENSE", 
    "NONE", 
    "PREMIUM", 
    "RECERTIFICATION_FORM", 
    "RESERVE_COMBINED_EXP", 
    "RESERVE_CREDITS", 
    "RESERVE_EXP", 
    "STYLE_2D", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardsBonusGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardsBonusGroups"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.getFlattenedBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.splitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.itemTypeName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.formattedShortDescription (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getSellPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.itemTypeID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.description (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.demountKitGuiType (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getOverlayType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.longDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getFullNameForResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.iconInfo (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.shortDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.isForSale (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.demountKitType (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.icon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.userName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getFormattedValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.intCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.inventoryCount (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.nationID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.bigIcon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardsBonusGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardsBonusGroups - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardsBonusGroups._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._emptyExtractor (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper.group (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCustomizations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractItems (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCurrency (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCrewSkins (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractTokens (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractGoodies (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCrewBook (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDemountKits (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDiscount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDiscounts (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDemountKit (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getGoodie (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.itemTypeName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.formattedShortDescription (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getSellPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.itemTypeID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.description (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getOverlayType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.longDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getFullNameForResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.iconInfo (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.shortDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.isForSale (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.icon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.userName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getFormattedValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.intCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.inventoryCount (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.nationID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.bigIcon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum._convert (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.QuestRewardsGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.QuestRewardsGroups - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.QuestRewardsGroups._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.itemTypeName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.formattedShortDescription (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getSellPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.itemTypeID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.description (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getOverlayType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.longDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getFullNameForResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.iconInfo (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.shortDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.isForSale (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.icon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.userName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getFormattedValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.intCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.inventoryCount (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.nationID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.bigIcon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._emptyExtractor (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper.group (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCustomizations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractLootBoxes (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractProgressionCustomizations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractItems (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCurrency (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractTman (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCurrencies (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractGoodies (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCrewBook (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractTokens (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getStyleID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getProgressLevel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getTokenID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getBranchID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **INHERITS** -> gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.inCooldown (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getQualityIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getTypeAsString (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getShortLeftTimeStr (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getBonusDescription (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getShopIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveResources (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.quality (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.category (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.longDescriptionSpecial (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__readyForEvent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getExpiryDateStr (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToActivate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.shortDescriptionSpecial (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isHidden (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.sellPrices (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getSellPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getDescription (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.mayPurchase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToUse (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getBuyPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToUpdate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._isEnoughMoney (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__buildPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getExpiryDate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isEventBooster (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.buyPrices (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getIsAttainable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.kpi (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isAvailable (Runtime property descriptor)