# gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip
- **Objects:** 334
- **Updated:** 2026-12-02 11:12:29

## Objects

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 79, 
  "attribute_names": [
    "Array", 
    "BlueprintsBonusSubtypes", 
    "Booster", 
    "CREW_BOOK_RARITY", 
    "DemountKit", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "ICustomizationService", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILootBoxSystemController", 
    "LOOTBOX_RANDOM_NATIONAL_BLUEPRINT", 
    "LootBoxRandomNationalBonus", 
    "MentoringLicense", 
    "R", 
    "RecertificationForm", 
    "StatisticsCategoryTooltipBonusModel", 
    "StatisticsCategoryTooltipView", 
    "StatisticsCategoryTooltipViewModel", 
    "TYPE_CHECKING", 
    "Type", 
    "ViewImpl", 
    "ViewSettings", 
    "_PACK_REWARDS", 
    "_getItemIcons", 
    "_getItemName", 
    "_isCrewBook", 
    "_isDemountKit", 
    "_isDirective", 
    "_isEquipment", 
    "_isOptionalDevice", 
    "_isPersonalReserves", 
    "_iter2DStyles", 
    "_iter3DStyles", 
    "_iterAttachments", 
    "_iterCustomizations", 
    "_iterGoodies", 
    "_iterItems", 
    "_iterRecruits", 
    "_iterStyles", 
    "_iterVehicles", 
    "_logger", 
    "_mergeCustomizations", 
    "_mergeNationalBlueprints", 
    "_pack2DStyles", 
    "_pack3DStyles", 
    "_packAttachments", 
    "_packBlueprints", 
    "_packBountyEquipment", 
    "_packBrochures", 
    "_packConsumables", 
    "_packCrewBooks", 
    "_packCrewMembers", 
    "_packCustomization", 
    "_packDirectives", 
    "_packExperimentalEquipment", 
    "_packGoodies", 
    "_packGuides", 
    "_packImprovedEquipment", 
    "_packItems", 
    "_packPersonalReserves", 
    "_packRations", 
    "_packStandardEquipment", 
    "_packVehicles", 
    "_setVehicleInfoModel", 
    "backport", 
    "blueprintBonusFactory", 
    "dependency", 
    "getItemTypeID", 
    "getRecruitInfo", 
    "getSingleVehicleForCustomization", 
    "logging", 
    "replaceNoneKwargsModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Security and Validation

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.removeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.BlueprintsBonusSubtypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FINAL_FRAGMENT", 
    "NATION_FRAGMENT", 
    "RANDOM_FRAGMENT", 
    "RANDOM_NATIONAL_FRAGMENT", 
    "UNIVERSAL_FRAGMENT", 
    "USE_CONGRATS", 
    "VEHICLE_FRAGMENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__buildPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveBoosterTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveBoostersByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__readyForEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getBonusDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getExpiryDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getExpiryDateStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getIsAttainable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getQualityIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getShortLeftTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getTypeAsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.inCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isEventBooster

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToActivate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToUse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.quality

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.CREW_BOOK_RARITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.bigIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.demountKitGuiType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.demountKitType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.formattedShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getFullNameForResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.iconInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.longDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LOOTBOX_RANDOM_NATIONAL_BLUEPRINT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

randomNationalBlueprint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LootBoxRandomNationalBonus__ICON_NAMES", 
    "_getWrappedBonusList", 
    "getCount", 
    "getIconName", 
    "getName", 
    "getValue", 
    "isCompensation", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.isCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.bigIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.formattedShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getFullNameForResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.iconInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.longDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.bigIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.formattedShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getFullNameForResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.iconInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.longDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getIcon", 
    "getLabel", 
    "getName", 
    "getOverlayType", 
    "getTankmanType", 
    "getValue", 
    "getVehicleType", 
    "setCount", 
    "setIcon", 
    "setLabel", 
    "setName", 
    "setOverlayType", 
    "setValue", 
    "tankman", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getTankmanType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_StatisticsCategoryTooltipView__bonusesCategory", 
    "_StatisticsCategoryTooltipView__customization", 
    "_StatisticsCategoryTooltipView__eventName", 
    "_StatisticsCategoryTooltipView__itemsCache", 
    "_StatisticsCategoryTooltipView__lootBoxes", 
    "_StatisticsCategoryTooltipView__setBonuses", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView._StatisticsCategoryTooltipView__setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "bonuses", 
    "getBonusesCategory", 
    "getBonusesType", 
    "getCompensatedCount", 
    "getEventName", 
    "setBonusesCategory", 
    "setCompensatedCount", 
    "setEventName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getBonusesCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getCompensatedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setBonusesCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setCompensatedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "ATTACHMENT", 
    "BATTLEBONUSX5", 
    "BLUEPRINTS", 
    "BOUNTYEQUIPMENT", 
    "BROCHURE", 
    "COMPONENTS", 
    "CONSUMABLES", 
    "CREDITS", 
    "CREWBONUSX3", 
    "CREWBOOK", 
    "CREWMEMBER", 
    "CRYSTAL", 
    "CUSTOMIZATIONS", 
    "DIRECTIVES", 
    "EXPERIMENTALEQUIPMENT", 
    "FREEXP", 
    "GOLD", 
    "GUIDE", 
    "IMPROVEDEQUIPMENT", 
    "LOOTBOX", 
    "MENTORINGLICENSE", 
    "PERSONALRESERVES", 
    "PREMIUMPLUS", 
    "RATIONS", 
    "RECERTIFICATIONFORM", 
    "STANDARDEQUIPMENT", 
    "STYLE", 
    "STYLE3D", 
    "VEHICLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Type._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Type"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._getItemIcons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._getItemName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isCrewBook

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isDemountKit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (goodie)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isDirective

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isOptionalDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isPersonalReserves

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (goodie)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iter2DStyles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iter3DStyles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterAttachments

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterCustomizations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterGoodies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterRecruits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterStyles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._mergeCustomizations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customizations)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._mergeNationalBlueprints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (blueprints)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._pack2DStyles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._pack3DStyles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packAttachments

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packBlueprints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packBountyEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packBrochures

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packConsumables

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packCrewBooks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packCrewMembers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packCustomization

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packDirectives

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packExperimentalEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packGoodies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model, criteria)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packGuides

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packImprovedEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model, criteria)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packPersonalReserves

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packRations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packStandardEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._setVehicleInfoModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.blueprintBonusFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.getItemTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.getSingleVehicleForCustomization

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customization)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.isCompensation (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getIconName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.formattedShortDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.description (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.longDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getFullNameForResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.iconInfo (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.shortDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.isForSale (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.icon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.userName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getFormattedValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.intCD (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.inventoryCount (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.nationID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.bigIcon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Type - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Type - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Type._member_type_ (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView._StatisticsCategoryTooltipView__setBonuses (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **INHERITS** -> gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.inCooldown (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getQualityIcon (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getTypeAsString (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getBonusDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.quality (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.category (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToActivate (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isHidden (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.sellPrices (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToUse (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getBuyPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._isEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getExpiryDate (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isEventBooster (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.buyPrices (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getIsAttainable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.kpi (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getLabel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setLabel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getTankmanType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.vehicle (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.tankman (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setBonusesCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setCompensatedCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.bonuses (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getBonusesCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getCompensatedCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.formattedShortDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.description (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.demountKitGuiType (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.longDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getFullNameForResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.iconInfo (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.shortDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.isForSale (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.demountKitType (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.icon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.userName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getFormattedValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.intCD (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getIcon (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.inventoryCount (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.nationID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.bigIcon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.formattedShortDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.description (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.longDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getFullNameForResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.iconInfo (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.shortDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.isForSale (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.icon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.userName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getFormattedValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.intCD (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.inventoryCount (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.nationID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.bigIcon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setString (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addString (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.remove (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array._gorg (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.reserve (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.BlueprintsBonusSubtypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)