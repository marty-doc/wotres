# goodies.goodie_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/goodies.goodie_helpers
- **Objects:** 73
- **Updated:** 2026-12-02 11:00:06

## Objects

### goodies.goodie_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/goodies/goodie_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 60, 
  "attribute_names": [
    "BuyGoldTankmen", 
    "BuyPet", 
    "BuyPremiumAccount", 
    "BuySlot", 
    "BuyVehicle", 
    "CURRENCY_TO_RESOURCE", 
    "CURRENCY_TO_RESOURCE_TYPE", 
    "Credits", 
    "CrewExperience", 
    "DemountOptionalDevice", 
    "DropSkill", 
    "EpicMeta", 
    "EpicPostBattle", 
    "Experience", 
    "FreeExperience", 
    "FreeXpCrewXpMultiResourceList", 
    "FreeXpMainXpMultiResourceList", 
    "FrontlineExperience", 
    "GOODIE_CONDITION_TO_TEXT", 
    "GOODIE_CONDITION_TYPE", 
    "GOODIE_RESOURCE_TO_TEXT", 
    "GOODIE_RESOURCE_TYPE", 
    "GOODIE_TARGET_TO_TEXT", 
    "GOODIE_TARGET_TYPE", 
    "GOODIE_TEXT_TO_CONDITION", 
    "GOODIE_TEXT_TO_RESOURCE", 
    "GOODIE_TEXT_TO_TARGET", 
    "Gold", 
    "GoodieData", 
    "GoodieDefinition", 
    "GoodieException", 
    "GoodieExpirationData", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "MaxVehicleLevel", 
    "PostBattle", 
    "RESOURCES", 
    "RESOURCE_TO_GOODIE_LOOKUP", 
    "TYPE_CHECKING", 
    "Type", 
    "XpTransfer", 
    "_CONDITIONS", 
    "_TARGETS", 
    "absolute_import", 
    "calcDefaultPrice", 
    "deepcopy", 
    "division", 
    "getPremiumCost", 
    "getPriceWithDiscount", 
    "loadDefinitions", 
    "loadPdata", 
    "namedtuple", 
    "viewitems", 
    "wipe"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.BuyGoldTankmen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### goodies.goodie_helpers.BuyPet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.BuyPremiumAccount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.BuySlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.BuyVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### goodies.goodie_helpers.Credits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Progression and Economy, Store and Purchases

### goodies.goodie_helpers.CrewExperience

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Crew and Skills, Progression and Economy, Store and Purchases

### goodies.goodie_helpers.DemountOptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

### goodies.goodie_helpers.DropSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

**Additional Topics:** Crew and Skills, Store and Purchases

### goodies.goodie_helpers.EpicMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTargetAvatar"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.EpicPostBattle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.PostBattle"
  ]
}

**Additional Topics:** Battle Logic, Store and Purchases

### goodies.goodie_helpers.Experience

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Progression and Economy, Store and Purchases

### goodies.goodie_helpers.FreeExperience

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Progression and Economy, Store and Purchases

### goodies.goodie_helpers.FreeXpCrewXpMultiResourceList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getSupportedResourceSubTypes"
  ], 
  "bases": [
    "goodies.goodie_multiple_resources.GoodieMultiResourceList"
  ]
}

**Additional Topics:** Crew and Skills, Resources and Configuration, Store and Purchases

### goodies.goodie_helpers.FreeXpCrewXpMultiResourceList._getSupportedResourceSubTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.FreeXpCrewXpMultiResourceList"
}

**Additional Topics:** Resources and Configuration, Crew and Skills, Store and Purchases

### goodies.goodie_helpers.FreeXpMainXpMultiResourceList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getSupportedResourceSubTypes"
  ], 
  "bases": [
    "goodies.goodie_multiple_resources.GoodieMultiResourceList"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_helpers.FreeXpMainXpMultiResourceList._getSupportedResourceSubTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.FreeXpMainXpMultiResourceList"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_helpers.FrontlineExperience

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Progression and Economy, Store and Purchases

### goodies.goodie_helpers.GOODIE_CONDITION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "MAX_VEHICLE_LEVEL"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GOODIE_RESOURCE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CREDITS", 
    "CREW_XP", 
    "FL_XP", 
    "FREE_XP", 
    "FREE_XP_CREW_XP", 
    "FREE_XP_MAIN_XP", 
    "GOLD", 
    "XP"
  ], 
  "bases": []
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_helpers.GOODIE_TARGET_TYPE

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

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.Gold

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GoodieData(variety, target, enabled, lifetime, useby, counter, autostart, condition, resource, expireAfter, roundToEndOfGameDay)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autostart", 
    "condition", 
    "counter", 
    "enabled", 
    "expireAfter", 
    "lifetime", 
    "resource", 
    "roundToEndOfGameDay", 
    "target", 
    "useby", 
    "variety"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Store and Purchases

### goodies.goodie_helpers.GoodieData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GoodieData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GoodieData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData.autostart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData.condition

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData.counter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Statistics and Analytics, Store and Purchases

### goodies.goodie_helpers.GoodieData.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData.expireAfter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData.lifetime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData.resource

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_helpers.GoodieData.roundToEndOfGameDay

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData.target

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData.useby

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieData.variety

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieDefinition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "apply", 
    "apply_delta", 
    "autostart", 
    "condition", 
    "counter", 
    "createDisabledGoodie", 
    "createGoodie", 
    "enabled", 
    "expireAfter", 
    "isActivatable", 
    "isCountable", 
    "isExpirable", 
    "isPastUseBy", 
    "isTimeLimited", 
    "lifetime", 
    "resource", 
    "roundToEndOfGameDay", 
    "target", 
    "uid", 
    "useby", 
    "value", 
    "variety"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.goodie_helpers.GoodieDefinition.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resources, applyToZero)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.goodie_helpers.GoodieDefinition.apply_delta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource, applyToZero)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.goodie_helpers.GoodieDefinition.createDisabledGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counter, expirations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.goodie_helpers.GoodieDefinition.createGoodie

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.goodie_helpers.GoodieDefinition.isActivatable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.goodie_helpers.GoodieDefinition.isCountable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.goodie_helpers.GoodieDefinition.isExpirable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.goodie_helpers.GoodieDefinition.isPastUseBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.goodie_helpers.GoodieDefinition.isTimeLimited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.goodie_helpers.GoodieException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### goodies.goodie_helpers.GoodieExpirationData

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

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieExpirationData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieExpirationData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GoodieExpirationData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieExpirationData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GoodieExpirationData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieExpirationData.amount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieExpirationData.booster

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.GoodieExpirationData.timestamp

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### goodies.goodie_helpers.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.MaxVehicleLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieConditions.Condition"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### goodies.goodie_helpers.PostBattle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTargetVehicle"
  ]
}

**Additional Topics:** Battle Logic, Store and Purchases

### goodies.goodie_helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_helpers.Type"
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.XpTransfer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.calcDefaultPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default, actual)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.getPremiumCost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (premiumCosts, goodie)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.getPriceWithDiscount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, resourceData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.loadDefinitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.goodie_helpers.loadPdata

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pdataGoodies, goodies, logID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.goodie_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### goodies.goodie_helpers.wipe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (goodies, pdata, leaveGold)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

## Relationships

- goodies.goodie_helpers.CrewExperience - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.DropSkill - **INHERITS** -> goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.goodie_helpers.EpicPostBattle - **INHERITS** -> goodies.GoodieTargets.PostBattle (Runtime class __bases__)
- goodies.goodie_helpers.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- goodies.goodie_helpers.Type - **DECLARES_METHOD** -> goodies.goodie_helpers.Type._gorg (Runtime class dictionary)
- goodies.goodie_helpers.MaxVehicleLevel - **INHERITS** -> goodies.GoodieConditions.Condition (Runtime class __bases__)
- goodies.goodie_helpers.GoodieData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- goodies.goodie_helpers.GoodieData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieData.roundToEndOfGameDay (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieData.autostart (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieData._make (Runtime class dictionary)
- goodies.goodie_helpers.GoodieData - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieData._replace (Runtime class dictionary)
- goodies.goodie_helpers.GoodieData - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieData._asdict (Runtime class dictionary)
- goodies.goodie_helpers.GoodieData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieData.lifetime (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieData.condition (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieData.target (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieData.resource (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieData.variety (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieData.counter (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieData.enabled (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieData.expireAfter (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieData.useby (Runtime property descriptor)
- goodies.goodie_helpers.Credits - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.FreeXpCrewXpMultiResourceList - **INHERITS** -> goodies.goodie_multiple_resources.GoodieMultiResourceList (Runtime class __bases__)
- goodies.goodie_helpers.FreeXpCrewXpMultiResourceList - **DECLARES_METHOD** -> goodies.goodie_helpers.FreeXpCrewXpMultiResourceList._getSupportedResourceSubTypes (Runtime class dictionary)
- goodies.goodie_helpers.FreeXpMainXpMultiResourceList - **INHERITS** -> goodies.goodie_multiple_resources.GoodieMultiResourceList (Runtime class __bases__)
- goodies.goodie_helpers.FreeXpMainXpMultiResourceList - **DECLARES_METHOD** -> goodies.goodie_helpers.FreeXpMainXpMultiResourceList._getSupportedResourceSubTypes (Runtime class dictionary)
- goodies.goodie_helpers.BuyGoldTankmen - **INHERITS** -> goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.goodie_helpers.GoodieExpirationData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- goodies.goodie_helpers.GoodieExpirationData - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieExpirationData._make (Runtime class dictionary)
- goodies.goodie_helpers.GoodieExpirationData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieExpirationData.timestamp (Runtime property descriptor)
- goodies.goodie_helpers.GoodieExpirationData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieExpirationData.amount (Runtime property descriptor)
- goodies.goodie_helpers.GoodieExpirationData - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieExpirationData._replace (Runtime class dictionary)
- goodies.goodie_helpers.GoodieExpirationData - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieExpirationData._asdict (Runtime class dictionary)
- goodies.goodie_helpers.GoodieExpirationData - **DECLARES_PROPERTY** -> goodies.goodie_helpers.GoodieExpirationData.booster (Runtime property descriptor)
- goodies.goodie_helpers.DemountOptionalDevice - **INHERITS** -> goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.goodie_helpers.Experience - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.BuySlot - **INHERITS** -> goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.goodie_helpers.BuyPremiumAccount - **INHERITS** -> goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.goodie_helpers.PostBattle - **INHERITS** -> goodies.GoodieTargets.GoodieTargetVehicle (Runtime class __bases__)
- goodies.goodie_helpers.FrontlineExperience - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.Gold - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.XpTransfer - **INHERITS** -> goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.goodie_helpers.GoodieException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- goodies.goodie_helpers.FreeExperience - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.BuyPet - **INHERITS** -> goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.goodie_helpers.BuyVehicle - **INHERITS** -> goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.goodie_helpers.GoodieDefinition - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.goodie_helpers.GoodieDefinition - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieDefinition.isExpirable (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieDefinition.isPastUseBy (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieDefinition.isCountable (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieDefinition.isActivatable (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieDefinition.isTimeLimited (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieDefinition.apply (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieDefinition.createDisabledGoodie (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieDefinition.apply_delta (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition - **DECLARES_METHOD** -> goodies.goodie_helpers.GoodieDefinition.createGoodie (Runtime class dictionary)
- goodies.goodie_helpers.EpicMeta - **INHERITS** -> goodies.GoodieTargets.GoodieTargetAvatar (Runtime class __bases__)