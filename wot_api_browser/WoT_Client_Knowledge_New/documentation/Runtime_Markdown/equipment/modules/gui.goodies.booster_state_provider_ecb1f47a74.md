# gui.goodies.booster_state_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.goodies.booster_state_provider
- **Objects:** 168
- **Updated:** 2026-12-02 11:05:51

## Objects

### gui.goodies.booster_state_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/goodies/booster_state_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "Booster", 
    "BoosterStateProvider", 
    "Event", 
    "GOODIE_STATE", 
    "GOODIE_TARGET_TYPE", 
    "GOODIE_VARIETY", 
    "GoodieVariable", 
    "IBoostersStateProvider", 
    "Money", 
    "Notifiable", 
    "PR2BoosterIDs", 
    "REQ_CRITERIA", 
    "SimpleNotifier", 
    "_NamedGoodieData", 
    "_logger", 
    "getServerTimeDiffInLocal", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster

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

### gui.goodies.booster_state_provider.Booster._Booster__buildPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster._Booster__getActiveBoosterTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster._Booster__getActiveBoostersByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster._Booster__getActiveResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster._Booster__readyForEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.getBonusDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.getDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.getExpiryDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.getExpiryDateStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.getIsAttainable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.getQualityIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.goodies.booster_state_provider.Booster.getShortLeftTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.getTypeAsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.inCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.isEventBooster

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.isReadyToActivate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.isReadyToUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.isReadyToUse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.goodies.booster_state_provider.Booster.quality

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Booster.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Booster"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_filterOutExpired", 
    "_timeTillNextNotification", 
    "addBooster", 
    "buildCache", 
    "clear", 
    "fini", 
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
    "haveBooster", 
    "isBoosterHiddenInShop", 
    "onAvatarBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "personalGoodies"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider._filterOutExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider._timeTillNextNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.addBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bID, booster, stateInfo, resourceData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.buildCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.getActiveBoosterTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.getActiveResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.getBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.getBoosterPriceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.getBoosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.getClanReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** Clans and Team Play, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.haveBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.isBoosterHiddenInShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.goodies.booster_state_provider.BoosterStateProvider.onAvatarBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.BoosterStateProvider.personalGoodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.BoosterStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Event"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.GOODIE_STATE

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

### gui.goodies.booster_state_provider.GOODIE_TARGET_TYPE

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

### gui.goodies.booster_state_provider.GOODIE_VARIETY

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

### gui.goodies.booster_state_provider.GoodieVariable

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GoodieVariable(state, finishTime, count, expirations)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "expirations", 
    "finishTime", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.GoodieVariable._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.GoodieVariable._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GoodieVariable object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.GoodieVariable._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GoodieVariable object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.GoodieVariable.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.GoodieVariable.expirations

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.GoodieVariable.finishTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.GoodieVariable.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.GoodieVariable"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.IBoostersStateProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
    "haveBooster", 
    "isBoosterHiddenInShop", 
    "personalGoodies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.IBoostersStateProvider.getActiveBoosterTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.IBoostersStateProvider.getActiveResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.IBoostersStateProvider.getBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.IBoostersStateProvider.getBoosterPriceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.IBoostersStateProvider.getBoosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.IBoostersStateProvider.getClanReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider"
}

**Additional Topics:** Clans and Team Play, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.IBoostersStateProvider.haveBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.IBoostersStateProvider.isBoosterHiddenInShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.goodies.booster_state_provider.IBoostersStateProvider.personalGoodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.IBoostersStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.goodies.booster_state_provider.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.goodies.booster_state_provider.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.goodies.booster_state_provider.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Money"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Notifiable"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Notifiable"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Notifiable"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### gui.goodies.booster_state_provider.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Notifiable"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### gui.goodies.booster_state_provider.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.Notifiable"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### gui.goodies.booster_state_provider.PR2BoosterIDs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ADVANCED_ITEMS", 
    "ALL_EXPIRABLE_ITEMS", 
    "ALL_ITEMS", 
    "ALL_NON_EXPIRABLE_ITEMS", 
    "CRED", 
    "CRED_DEF", 
    "EXPIRABLE_ADVANCED_ITEMS", 
    "EXPIRABLE_STANDARD_ITEMS", 
    "EXPR_CRED_DEF_14D", 
    "EXPR_CRED_DEF_28D", 
    "EXPR_CRED_DEF_7D", 
    "EXPR_XP_14D", 
    "EXPR_XP_28D", 
    "EXPR_XP_7D", 
    "EXPR_XP_CREW_FREE_14D", 
    "EXPR_XP_CREW_FREE_28D", 
    "EXPR_XP_CREW_FREE_7D", 
    "EXPR_XP_CREW_FREE_DEF_14D", 
    "EXPR_XP_CREW_FREE_DEF_28D", 
    "EXPR_XP_CREW_FREE_DEF_7D", 
    "EXPR_XP_DEF_14D", 
    "EXPR_XP_DEF_28D", 
    "EXPR_XP_DEF_7D", 
    "STANDARD_ITEMS", 
    "XP", 
    "XP_CREW_FREE", 
    "XP_CREW_FREE_DEF", 
    "XP_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

### gui.goodies.booster_state_provider.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

### gui.goodies.booster_state_provider.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.booster_state_provider.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.booster_state_provider.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider.SimpleNotifier"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### gui.goodies.booster_state_provider._NamedGoodieData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getTargetValue"
  ], 
  "bases": [
    "goodies.goodie_helpers.GoodieData"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider._NamedGoodieData.getTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.booster_state_provider._NamedGoodieData"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.booster_state_provider._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Store and Purchases

### gui.goodies.booster_state_provider.getServerTimeDiffInLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

## Relationships

- gui.goodies.booster_state_provider.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.booster_state_provider.Notifiable - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Notifiable.startNotification (Runtime class dictionary)
- gui.goodies.booster_state_provider.Notifiable - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Notifiable.addNotificators (Runtime class dictionary)
- gui.goodies.booster_state_provider.Notifiable - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Notifiable.clearNotification (Runtime class dictionary)
- gui.goodies.booster_state_provider.Notifiable - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Notifiable.stopNotification (Runtime class dictionary)
- gui.goodies.booster_state_provider.Notifiable - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Notifiable.addNotificator (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.booster_state_provider.IBoostersStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.IBoostersStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.IBoostersStateProvider.getBoosters (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.IBoostersStateProvider.getActiveResources (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.IBoostersStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.IBoostersStateProvider.haveBooster (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.IBoostersStateProvider.getClanReserves (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.IBoostersStateProvider.personalGoodies (Runtime property descriptor)
- gui.goodies.booster_state_provider.IBoostersStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.IBoostersStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.goodies.booster_state_provider.IBoostersStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.IBoostersStateProvider.getBooster (Runtime class dictionary)
- gui.goodies.booster_state_provider.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.goodies.booster_state_provider.SimpleNotifier - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.getActiveResources (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider._timeTillNextNotification (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider._filterOutExpired (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.getClanReserves (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.BoosterStateProvider.personalGoodies (Runtime property descriptor)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.fini (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.onAvatarBecomePlayer (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.onAvatarBecomeNonPlayer (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.addBooster (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.getBoosters (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.haveBooster (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.clear (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.buildCache (Runtime class dictionary)
- gui.goodies.booster_state_provider.BoosterStateProvider - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.BoosterStateProvider.getBooster (Runtime class dictionary)
- gui.goodies.booster_state_provider - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.goodies.booster_state_provider.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.booster_state_provider.Money - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Money.gold (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.getShortage (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.replace (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money._setValue (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.apply (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Money.eventCoin (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Money.equipCoin (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.iterallitems (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.getNegative (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.toMoneyTuple (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.hasMoney (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.get (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Money.bpcoin (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.replaceAll (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.iteritems (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.copy (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Money.crystal (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.getPositive (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.toAbs (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.getCurrency (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.isDefined (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.makeMoney (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.isCompound (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.extractMoneyDict (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money._Money__convert (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.isSet (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Money.currencies (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.exchange (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.makeFrom (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.isCurrencyDefined (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money._copy (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.toNonNegative (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.toDictsList (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.toSignDict (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.getSetCurrencies (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Money.credits (Runtime property descriptor)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.items (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.toDict (Runtime class dictionary)
- gui.goodies.booster_state_provider.Money - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Money.getSignValue (Runtime class dictionary)
- gui.goodies.booster_state_provider.GoodieVariable - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.goodies.booster_state_provider.GoodieVariable - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.GoodieVariable.count (Runtime property descriptor)
- gui.goodies.booster_state_provider.GoodieVariable - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.GoodieVariable.expirations (Runtime property descriptor)
- gui.goodies.booster_state_provider.GoodieVariable - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.GoodieVariable._make (Runtime class dictionary)
- gui.goodies.booster_state_provider.GoodieVariable - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.GoodieVariable._replace (Runtime class dictionary)
- gui.goodies.booster_state_provider.GoodieVariable - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.GoodieVariable._asdict (Runtime class dictionary)
- gui.goodies.booster_state_provider.GoodieVariable - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.GoodieVariable.finishTime (Runtime property descriptor)
- gui.goodies.booster_state_provider.GoodieVariable - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.GoodieVariable.state (Runtime property descriptor)
- gui.goodies.booster_state_provider.PR2BoosterIDs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.booster_state_provider._NamedGoodieData - **INHERITS** -> goodies.goodie_helpers.GoodieData (Runtime class __bases__)
- gui.goodies.booster_state_provider._NamedGoodieData - **DECLARES_METHOD** -> gui.goodies.booster_state_provider._NamedGoodieData.getTargetValue (Runtime class dictionary)
- gui.goodies.booster_state_provider - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.goodies.booster_state_provider - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.goodies.booster_state_provider.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.goodies.booster_state_provider.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.goodies.booster_state_provider.Event - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Event.clear (Runtime class dictionary)
- gui.goodies.booster_state_provider - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.goodies.booster_state_provider.Booster - **INHERITS** -> gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.inCooldown (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.getQualityIcon (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.getTypeAsString (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.getBonusDescription (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.getShopIcon (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.quality (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.category (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.isReadyToActivate (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.isHidden (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.sellPrices (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.getSellPrice (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.getDescription (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.mayPurchase (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.isReadyToUse (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.getBuyPrice (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster._isEnoughMoney (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.getExpiryDate (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.isEventBooster (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.buyPrices (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_METHOD** -> gui.goodies.booster_state_provider.Booster.getIsAttainable (Runtime class dictionary)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.kpi (Runtime property descriptor)
- gui.goodies.booster_state_provider.Booster - **DECLARES_PROPERTY** -> gui.goodies.booster_state_provider.Booster.isAvailable (Runtime property descriptor)