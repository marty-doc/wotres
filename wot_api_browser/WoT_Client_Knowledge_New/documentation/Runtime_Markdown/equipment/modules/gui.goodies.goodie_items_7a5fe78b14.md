# gui.goodies.goodie_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.goodies.goodie_items
- **Objects:** 350
- **Updated:** 2026-12-02 11:05:53

## Objects

### gui.goodies.goodie_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/goodies/goodie_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "BOOSTERS_ORDERS", 
    "BOOSTER_QUALITY_NAMES", 
    "BigWorld", 
    "Booster", 
    "BoosterCategory", 
    "BoosterUICommon", 
    "BoostersType", 
    "CONST_CONTAINER", 
    "ClanReservePresenter", 
    "Currency", 
    "DEMOUNT_KIT_NAMES", 
    "DemountKit", 
    "FORT_ORDER_TYPE", 
    "GOODIE_RESOURCE_TYPE", 
    "GOODIE_STATE", 
    "GOODIE_TARGET_TYPE", 
    "GOODIE_TEXT_TO_RESOURCE", 
    "GOODIE_TYPE_TO_KPI_NAME_MAP", 
    "GOODIE_VARIETY", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GUI_SETTINGS", 
    "GoodieExpirationData", 
    "GoodieType", 
    "ICONS_SIZES", 
    "IEpicBattleMetaGameController", 
    "ITEM_PRICES_EMPTY", 
    "ITEM_PRICE_EMPTY", 
    "ItemPrice", 
    "ItemPrices", 
    "KPI", 
    "MAX_ACTIVATED_BY_CATEGORY", 
    "MAX_ACTIVE_BOOSTERS_COUNT", 
    "MENU", 
    "MONEY_UNDEFINED", 
    "MentoringLicense", 
    "PREMIUM_BOOSTER_IDS", 
    "PersonalPetDiscount", 
    "PersonalVehicleDiscount", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RecertificationForm", 
    "STORE_CONSTANTS", 
    "UNATTAINABLE_BOOSTER_IDS", 
    "_BOOSTER_QUALITY_VALUES", 
    "_BOOSTER_TYPE_NAMES", 
    "_BOOSTER_TYPE_TEXT", 
    "_CLAN_RESERVE_TO_GUI_TYPE", 
    "_GUI_TYPE_TO_CLAN_RESERVE", 
    "_Goodie", 
    "_PersonalDiscount", 
    "_ms", 
    "backport", 
    "dependency", 
    "first", 
    "getActionPrc", 
    "getBoosterGuiType", 
    "getFullNameForBoosterIcon", 
    "nations", 
    "partial", 
    "replaceHyphenToUnderscore", 
    "text_styles", 
    "time", 
    "time_utils", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BOOSTER_QUALITY_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster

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

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster._Booster__buildPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster._Booster__getActiveBoosterTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster._Booster__getActiveBoostersByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster._Booster__getActiveResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster._Booster__readyForEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.getBonusDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.getDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.getExpiryDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.getExpiryDateStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.getIsAttainable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.getQualityIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.goodies.goodie_items.Booster.getShortLeftTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.getTypeAsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.inCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.isEventBooster

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.isReadyToActivate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.isReadyToUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.isReadyToUse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.goodies.goodie_items.Booster.quality

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.Booster.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterCategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.BoosterCategory"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bigIcon", 
    "bigTooltipIcon", 
    "boosterGuiType", 
    "boosterID", 
    "boosterType", 
    "category", 
    "description", 
    "getCooldownAsPercent", 
    "getEffectTimeStr", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getIsAttainable", 
    "getIsPremium", 
    "getUsageLeftTime", 
    "getUsageLeftTimeStr", 
    "icon", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.bigIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.bigTooltipIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.boosterGuiType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.boosterID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.boosterType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.getCooldownAsPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.getEffectTimeStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** Visual Effects, User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.getFullNameForResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.getIsAttainable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.getIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.goodies.goodie_items.BoosterUICommon.getUsageLeftTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.getUsageLeftTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoosterUICommon.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.BoostersType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ClanReservePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "boosterType", 
    "category", 
    "clanReserveType", 
    "effectTime", 
    "effectValue", 
    "finishTime", 
    "getFormattedValue", 
    "inCooldown", 
    "state"
  ], 
  "bases": [
    "gui.goodies.goodie_items.BoosterUICommon"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Store and Purchases

### gui.goodies.goodie_items.ClanReservePresenter.boosterType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

**Additional Topics:** Clans and Team Play, User Interface, Store and Purchases

### gui.goodies.goodie_items.ClanReservePresenter.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

**Additional Topics:** Clans and Team Play, User Interface, Store and Purchases

### gui.goodies.goodie_items.ClanReservePresenter.clanReserveType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

**Additional Topics:** Clans and Team Play, User Interface, Store and Purchases

### gui.goodies.goodie_items.ClanReservePresenter.effectTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

**Additional Topics:** Clans and Team Play, Visual Effects, User Interface, Store and Purchases

### gui.goodies.goodie_items.ClanReservePresenter.effectValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

**Additional Topics:** Clans and Team Play, Visual Effects, User Interface, Store and Purchases

### gui.goodies.goodie_items.ClanReservePresenter.finishTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

**Additional Topics:** Clans and Team Play, User Interface, Store and Purchases

### gui.goodies.goodie_items.ClanReservePresenter.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

**Additional Topics:** Clans and Team Play, User Interface, Store and Purchases

### gui.goodies.goodie_items.ClanReservePresenter.inCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

**Additional Topics:** Clans and Team Play, User Interface, Store and Purchases

### gui.goodies.goodie_items.ClanReservePresenter.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

**Additional Topics:** Clans and Team Play, User Interface, Store and Purchases

### gui.goodies.goodie_items.GOODIE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.GOODIE_TARGET_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EPIC_POST_BATTLE", 
    "ON_BUY_GOLD_TANKMEN", 
    "ON_BUY_PET", 
    "ON_BUY_PREMIUM", 
    "ON_BUY_SLOT", 
    "ON_BUY_VEHICLE", 
    "ON_DEMOUNT_OPTIONAL_DEVICE", 
    "ON_DROP_SKILL", 
    "ON_EPIC_META", 
    "ON_POST_BATTLE", 
    "XP_TRANSFER"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.GOODIE_VARIETY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.goodie_items.GoodieExpirationData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GoodieExpirationData(booster, timestamp, amount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amount", 
    "booster", 
    "timestamp"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.GoodieExpirationData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.GoodieExpirationData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GoodieExpirationData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.GoodieExpirationData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GoodieExpirationData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.GoodieExpirationData.amount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.GoodieExpirationData.booster

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.GoodieExpirationData.timestamp

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ICONS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X232", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X550", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Store and Purchases, Battle Logic, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Store and Purchases, Battle Logic, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Store and Purchases, Battle Logic, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Store and Purchases, Battle Logic, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Store and Purchases, Battle Logic, Entities and Components, User Interface

### gui.goodies.goodie_items.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.goodies.goodie_items.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.goodies.goodie_items.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

**Additional Topics:** Store and Purchases, Battle Logic, Entities and Components, User Interface

### gui.goodies.goodie_items.ItemPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ItemPrice"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrice"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrice"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrice"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.goodies.goodie_items.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrice"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrice"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ItemPrice"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ItemPrices__itemAltPrice", 
    "_ItemPrices__itemPrice", 
    "_priceValueGenerator", 
    "getMaxValuesAsMoney", 
    "getMinItemPriceByCurrency", 
    "getSum", 
    "hasAltPrice", 
    "hasPriceIn", 
    "itemAltPrice", 
    "itemPrice", 
    "iteritems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrices._priceValueGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrices"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrices.getMaxValuesAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrices"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrices.getMinItemPriceByCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrices"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.goodies.goodie_items.ItemPrices.getSum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrices"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrices.hasAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrices"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrices.hasPriceIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrices"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrices.itemAltPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ItemPrices"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrices.itemPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ItemPrices"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.ItemPrices.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.ItemPrices"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MAX_ACTIVE_BOOSTERS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.goodie_items.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.goodie_items.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.goodie_items.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.goodie_items.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.goodie_items.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.goodie_items.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.goodie_items.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### gui.goodies.goodie_items.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Store and Purchases

### gui.goodies.goodie_items.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Store and Purchases

### gui.goodies.goodie_items.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Store and Purchases

### gui.goodies.goodie_items.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.MENU"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.PersonalPetDiscount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "description"
  ], 
  "bases": [
    "gui.goodies.goodie_items._PersonalDiscount"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.PersonalPetDiscount.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.PersonalPetDiscount"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.goodie_items.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Crew and Skills, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.goodies.goodie_items.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.goodies.goodie_items.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, File System and Packages, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.goodies.goodie_items.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.goodies.goodie_items.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.goodie_items._Goodie

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_Goodie__getDescrAttribute", 
    "_Goodie__getStateAttribute", 
    "bigIcon", 
    "count", 
    "description", 
    "effectTime", 
    "effectValue", 
    "enabled", 
    "expirations", 
    "expireAfter", 
    "finishTime", 
    "getAmountExpiringBy", 
    "getExpiringAmount", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getTimeLeftToNextExpiry", 
    "goodieID", 
    "icon", 
    "isExpirable", 
    "isInAccount", 
    "maxCount", 
    "nextExpiryTime", 
    "state", 
    "useby", 
    "userName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie._Goodie__getDescrAttribute

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases, XML and Game Configuration

### gui.goodies.goodie_items._Goodie._Goodie__getStateAttribute

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases, XML and Game Configuration

### gui.goodies.goodie_items._Goodie.bigIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.count

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.effectTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** Visual Effects, User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.effectValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** Visual Effects, User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.expirations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.expireAfter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.finishTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.getAmountExpiringBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.getExpiringAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.getFullNameForResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases

### gui.goodies.goodie_items._Goodie.getTimeLeftToNextExpiry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.goodieID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.isExpirable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.isInAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.maxCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.nextExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.useby

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._Goodie.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._PersonalDiscount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "discountID", 
    "getFormattedValue", 
    "limit", 
    "targetName", 
    "targetType", 
    "targetValue"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._PersonalDiscount.discountID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._PersonalDiscount.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._PersonalDiscount.limit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._PersonalDiscount.targetName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._PersonalDiscount.targetType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items._PersonalDiscount.targetValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.getActionPrc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, defaultPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.getBoosterGuiType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (boosterType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.getFullNameForBoosterIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.goodie_items.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- gui.goodies.goodie_items.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getResource (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS - **DECLARES_METHOD** -> gui.goodies.goodie_items.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.goodies.goodie_items - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.goodies.goodie_items.ItemPrices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.ItemPrices - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrices.getMinItemPriceByCurrency (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ItemPrices.itemAltPrice (Runtime property descriptor)
- gui.goodies.goodie_items.ItemPrices - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrices.getMaxValuesAsMoney (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrices.hasPriceIn (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ItemPrices.itemPrice (Runtime property descriptor)
- gui.goodies.goodie_items.ItemPrices - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrices.getSum (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrices._priceValueGenerator (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrices.iteritems (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrices.hasAltPrice (Runtime class dictionary)
- gui.goodies.goodie_items - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.goodies.goodie_items.BoosterUICommon - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.BoosterUICommon.category (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.BoosterUICommon.description (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.BoosterUICommon.boosterGuiType (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.BoosterUICommon.boosterType (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.BoosterUICommon.boosterID (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_METHOD** -> gui.goodies.goodie_items.BoosterUICommon.getEffectTimeStr (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_METHOD** -> gui.goodies.goodie_items.BoosterUICommon.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_METHOD** -> gui.goodies.goodie_items.BoosterUICommon.getIsPremium (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.BoosterUICommon.bigTooltipIcon (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_METHOD** -> gui.goodies.goodie_items.BoosterUICommon.getUsageLeftTimeStr (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.BoosterUICommon.userName (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_METHOD** -> gui.goodies.goodie_items.BoosterUICommon.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_METHOD** -> gui.goodies.goodie_items.BoosterUICommon.getCooldownAsPercent (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_METHOD** -> gui.goodies.goodie_items.BoosterUICommon.getIsAttainable (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_METHOD** -> gui.goodies.goodie_items.BoosterUICommon.getUsageLeftTime (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.BoosterUICommon.icon (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.BoosterUICommon.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.count (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.expirations (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.effectTime (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.effectValue (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_METHOD** -> gui.goodies.goodie_items._Goodie._Goodie__getStateAttribute (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie - **DECLARES_METHOD** -> gui.goodies.goodie_items._Goodie.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.maxCount (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.icon (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.finishTime (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_METHOD** -> gui.goodies.goodie_items._Goodie.getExpiringAmount (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.goodieID (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_METHOD** -> gui.goodies.goodie_items._Goodie.getAmountExpiringBy (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.userName (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.description (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.isExpirable (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.enabled (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.isInAccount (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_METHOD** -> gui.goodies.goodie_items._Goodie.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.state (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.expireAfter (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_METHOD** -> gui.goodies.goodie_items._Goodie._Goodie__getDescrAttribute (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie - **DECLARES_METHOD** -> gui.goodies.goodie_items._Goodie.getTimeLeftToNextExpiry (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.nextExpiryTime (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._Goodie.useby (Runtime property descriptor)
- gui.goodies.goodie_items.BOOSTER_QUALITY_NAMES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.goodies.goodie_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.goodies.goodie_items.BoosterCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.goodies.goodie_items.BoosterCategory - **DECLARES_METHOD** -> gui.goodies.goodie_items.BoosterCategory._member_type_ (Runtime class dictionary)
- gui.goodies.goodie_items.ICONS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.goodies.goodie_items - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.goodies.goodie_items - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.goodies.goodie_items.ClanReservePresenter - **INHERITS** -> gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.goodies.goodie_items.ClanReservePresenter - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ClanReservePresenter.finishTime (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ClanReservePresenter.category (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ClanReservePresenter.clanReserveType (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ClanReservePresenter.inCooldown (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ClanReservePresenter.boosterType (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ClanReservePresenter.effectTime (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ClanReservePresenter.effectValue (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ClanReservePresenter.state (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter - **DECLARES_METHOD** -> gui.goodies.goodie_items.ClanReservePresenter.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items.GoodieExpirationData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.goodies.goodie_items.GoodieExpirationData - **DECLARES_METHOD** -> gui.goodies.goodie_items.GoodieExpirationData._make (Runtime class dictionary)
- gui.goodies.goodie_items.GoodieExpirationData - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.GoodieExpirationData.timestamp (Runtime property descriptor)
- gui.goodies.goodie_items.GoodieExpirationData - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.GoodieExpirationData.amount (Runtime property descriptor)
- gui.goodies.goodie_items.GoodieExpirationData - **DECLARES_METHOD** -> gui.goodies.goodie_items.GoodieExpirationData._replace (Runtime class dictionary)
- gui.goodies.goodie_items.GoodieExpirationData - **DECLARES_METHOD** -> gui.goodies.goodie_items.GoodieExpirationData._asdict (Runtime class dictionary)
- gui.goodies.goodie_items.GoodieExpirationData - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.GoodieExpirationData.booster (Runtime property descriptor)
- gui.goodies.goodie_items._PersonalDiscount - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodie_items._PersonalDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._PersonalDiscount.targetType (Runtime property descriptor)
- gui.goodies.goodie_items._PersonalDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._PersonalDiscount.discountID (Runtime property descriptor)
- gui.goodies.goodie_items._PersonalDiscount - **DECLARES_METHOD** -> gui.goodies.goodie_items._PersonalDiscount.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items._PersonalDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._PersonalDiscount.limit (Runtime property descriptor)
- gui.goodies.goodie_items._PersonalDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._PersonalDiscount.targetValue (Runtime property descriptor)
- gui.goodies.goodie_items._PersonalDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items._PersonalDiscount.targetName (Runtime property descriptor)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.goodies.goodie_items.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.goodies.goodie_items - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.goodies.goodie_items.PersonalPetDiscount - **INHERITS** -> gui.goodies.goodie_items._PersonalDiscount (Runtime class __bases__)
- gui.goodies.goodie_items.PersonalPetDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.PersonalPetDiscount.description (Runtime property descriptor)
- gui.goodies.goodie_items - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.goodies.goodie_items.Booster - **INHERITS** -> gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.inCooldown (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.getQualityIcon (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.getTypeAsString (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.getBonusDescription (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.getShopIcon (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.quality (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.category (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.isReadyToActivate (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.isHidden (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.sellPrices (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.getSellPrice (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.getDescription (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.mayPurchase (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.isReadyToUse (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.getBuyPrice (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster._isEnoughMoney (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.getExpiryDate (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.isEventBooster (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.buyPrices (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_METHOD** -> gui.goodies.goodie_items.Booster.getIsAttainable (Runtime class dictionary)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.kpi (Runtime property descriptor)
- gui.goodies.goodie_items.Booster - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.Booster.isAvailable (Runtime property descriptor)
- gui.goodies.goodie_items.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.ItemPrice - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ItemPrice.price (Runtime property descriptor)
- gui.goodies.goodie_items.ItemPrice - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrice.getCurrency (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrice - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrice.isDefined (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrice - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.ItemPrice.defPrice (Runtime property descriptor)
- gui.goodies.goodie_items.ItemPrice - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrice - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrice - **DECLARES_METHOD** -> gui.goodies.goodie_items.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.header_level (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.browser_customtitle (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.nations (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.tank_params (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.datetime_months_full (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.contextmenu (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.tankmen (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.internetProviderTariff (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.denunciation (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.datetime_months (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.classesShort (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.loading_battletypes (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.internetProviderName (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.levels_roman (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.levels (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.datetime_months_short (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.header_vehicletype (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.goodies.goodie_items.MENU - **DECLARES_METHOD** -> gui.goodies.goodie_items.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.itemTypeName (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_METHOD** -> gui.goodies.goodie_items.DemountKit.formattedShortDescription (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit - **DECLARES_METHOD** -> gui.goodies.goodie_items.DemountKit.getSellPrice (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.itemTypeID (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.description (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.demountKitGuiType (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_METHOD** -> gui.goodies.goodie_items.DemountKit.getOverlayType (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.longDescription (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_METHOD** -> gui.goodies.goodie_items.DemountKit.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.iconInfo (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.shortDescription (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.isForSale (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.demountKitType (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.icon (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.userName (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_METHOD** -> gui.goodies.goodie_items.DemountKit.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.intCD (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_METHOD** -> gui.goodies.goodie_items.DemountKit.getIcon (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.inventoryCount (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.nationID (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.DemountKit.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.KPI - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.KPI.name (Runtime property descriptor)
- gui.goodies.goodie_items.KPI - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.KPI.vehicleTypes (Runtime property descriptor)
- gui.goodies.goodie_items.KPI - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.KPI.type (Runtime property descriptor)
- gui.goodies.goodie_items.KPI - **DECLARES_METHOD** -> gui.goodies.goodie_items.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.goodies.goodie_items.KPI - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.KPI.value (Runtime property descriptor)
- gui.goodies.goodie_items.KPI - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.KPI.specValue (Runtime property descriptor)
- gui.goodies.goodie_items.KPI - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.KPI.isDebuff (Runtime property descriptor)
- gui.goodies.goodie_items.KPI - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.KPI.isPositive (Runtime property descriptor)
- gui.goodies.goodie_items.KPI - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.KPI.situational (Runtime property descriptor)
- gui.goodies.goodie_items.KPI - **DECLARES_METHOD** -> gui.goodies.goodie_items.KPI.getDescriptionR (Runtime class dictionary)
- gui.goodies.goodie_items.KPI - **DECLARES_METHOD** -> gui.goodies.goodie_items.KPI.Type (Runtime class dictionary)
- gui.goodies.goodie_items.KPI - **DECLARES_METHOD** -> gui.goodies.goodie_items.KPI.Name (Runtime class dictionary)
- gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.goodies.goodie_items.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.goodies.goodie_items.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.goodies.goodie_items.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.goodies.goodie_items.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.goodies.goodie_items.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.goodies.goodie_items.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.goodies.goodie_items.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.goodies.goodie_items.MentoringLicense - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.itemTypeName (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_METHOD** -> gui.goodies.goodie_items.MentoringLicense.formattedShortDescription (Runtime class dictionary)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_METHOD** -> gui.goodies.goodie_items.MentoringLicense.getSellPrice (Runtime class dictionary)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.itemTypeID (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.description (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_METHOD** -> gui.goodies.goodie_items.MentoringLicense.getOverlayType (Runtime class dictionary)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.longDescription (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_METHOD** -> gui.goodies.goodie_items.MentoringLicense.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.iconInfo (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.shortDescription (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.isForSale (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.icon (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.userName (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_METHOD** -> gui.goodies.goodie_items.MentoringLicense.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.intCD (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.inventoryCount (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.nationID (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.MentoringLicense.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.itemTypeName (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_METHOD** -> gui.goodies.goodie_items.RecertificationForm.formattedShortDescription (Runtime class dictionary)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_METHOD** -> gui.goodies.goodie_items.RecertificationForm.getSellPrice (Runtime class dictionary)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.itemTypeID (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.description (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_METHOD** -> gui.goodies.goodie_items.RecertificationForm.getOverlayType (Runtime class dictionary)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.longDescription (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_METHOD** -> gui.goodies.goodie_items.RecertificationForm.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.iconInfo (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.shortDescription (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.isForSale (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.icon (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.userName (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_METHOD** -> gui.goodies.goodie_items.RecertificationForm.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.intCD (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.inventoryCount (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.nationID (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.RecertificationForm.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.goodies.goodie_items - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.goodies.goodie_items.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.goodies.goodie_items.Currency - **DECLARES_METHOD** -> gui.goodies.goodie_items.Currency.currencyExternalName (Runtime class dictionary)
- gui.goodies.goodie_items.Currency - **DECLARES_METHOD** -> gui.goodies.goodie_items.Currency.currencyInternalName (Runtime class dictionary)
- gui.goodies.goodie_items.Currency - **DECLARES_METHOD** -> gui.goodies.goodie_items.Currency.convertExternal (Runtime class dictionary)
- gui.goodies.goodie_items.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items - **IMPORTS** -> time (Runtime module namespace reference)
- gui.goodies.goodie_items.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.goodie_items.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.goodies.goodie_items.FORT_ORDER_TYPE - **DECLARES_METHOD** -> gui.goodies.goodie_items.FORT_ORDER_TYPE.isOrderPermanent (Runtime class dictionary)
- gui.goodies.goodie_items.FORT_ORDER_TYPE - **DECLARES_METHOD** -> gui.goodies.goodie_items.FORT_ORDER_TYPE.isOrderCompatible (Runtime class dictionary)
- gui.goodies.goodie_items.PersonalVehicleDiscount - **INHERITS** -> gui.goodies.goodie_items._PersonalDiscount (Runtime class __bases__)
- gui.goodies.goodie_items.PersonalVehicleDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.PersonalVehicleDiscount.userName (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalVehicleDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.PersonalVehicleDiscount.description (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalVehicleDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.PersonalVehicleDiscount.targetName (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalVehicleDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.PersonalVehicleDiscount.effectValue (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalVehicleDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.PersonalVehicleDiscount.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalVehicleDiscount - **DECLARES_METHOD** -> gui.goodies.goodie_items.PersonalVehicleDiscount._PersonalVehicleDiscount__getEffectValue (Runtime class dictionary)
- gui.goodies.goodie_items.PersonalVehicleDiscount - **DECLARES_PROPERTY** -> gui.goodies.goodie_items.PersonalVehicleDiscount.icon (Runtime property descriptor)