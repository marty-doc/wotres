# goodies.GoodieTargets

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/goodies.GoodieTargets
- **Objects:** 21
- **Updated:** 2026-12-02 11:00:06

## Objects

### goodies.GoodieTargets

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/goodies/GoodieTargets.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BuyGoldTankmen", 
    "BuyPet", 
    "BuyPremiumAccount", 
    "BuySlot", 
    "BuyVehicle", 
    "DemountOptionalDevice", 
    "DropSkill", 
    "EpicMeta", 
    "EpicPostBattle", 
    "GoodieTarget", 
    "GoodieTargetAvatar", 
    "GoodieTargetType", 
    "GoodieTargetVehicle", 
    "HangarTarget", 
    "PostBattle", 
    "TypeVar", 
    "XpTransfer", 
    "absolute_import"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.GoodieTargets.BuyGoldTankmen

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

### goodies.GoodieTargets.BuyPet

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

### goodies.GoodieTargets.BuyPremiumAccount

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

### goodies.GoodieTargets.BuySlot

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

### goodies.GoodieTargets.BuyVehicle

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

### goodies.GoodieTargets.DemountOptionalDevice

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

### goodies.GoodieTargets.DropSkill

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

### goodies.GoodieTargets.EpicMeta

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

### goodies.GoodieTargets.EpicPostBattle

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

### goodies.GoodieTargets.GoodieTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "limit", 
    "targetID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.GoodieTargets.GoodieTarget.limit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.GoodieTargets.GoodieTarget"
}

**Additional Topics:** Store and Purchases

### goodies.GoodieTargets.GoodieTarget.targetID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.GoodieTargets.GoodieTarget"
}

**Additional Topics:** Store and Purchases

### goodies.GoodieTargets.GoodieTargetAvatar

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

**Additional Topics:** Entities and Components, Store and Purchases

### goodies.GoodieTargets.GoodieTargetType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.GoodieTargets.GoodieTargetVehicle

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

**Additional Topics:** Store and Purchases, Vehicles

### goodies.GoodieTargets.HangarTarget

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

**Additional Topics:** Hangar and Garage, Store and Purchases

### goodies.GoodieTargets.PostBattle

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

### goodies.GoodieTargets.TypeVar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.GoodieTargets.TypeVar._get_type_vars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tvars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieTargets.TypeVar"
}

**Additional Topics:** Store and Purchases

### goodies.GoodieTargets.XpTransfer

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

## Relationships

- goodies.GoodieTargets.EpicPostBattle - **INHERITS** -> goodies.GoodieTargets.PostBattle (Runtime class __bases__)
- goodies.GoodieTargets.BuySlot - **INHERITS** -> goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.GoodieTargets.TypeVar - **INHERITS** -> typing._TypingBase (Runtime class __bases__)
- goodies.GoodieTargets.TypeVar - **DECLARES_METHOD** -> goodies.GoodieTargets.TypeVar._get_type_vars (Runtime class dictionary)
- goodies.GoodieTargets.BuyPet - **INHERITS** -> goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.GoodieTargets.BuyVehicle - **INHERITS** -> goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.GoodieTargets.GoodieTargetVehicle - **INHERITS** -> goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.GoodieTargets.EpicMeta - **INHERITS** -> goodies.GoodieTargets.GoodieTargetAvatar (Runtime class __bases__)
- goodies.GoodieTargets.DemountOptionalDevice - **INHERITS** -> goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.GoodieTargets.BuyGoldTankmen - **INHERITS** -> goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.GoodieTargets.HangarTarget - **INHERITS** -> goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.GoodieTargets.XpTransfer - **INHERITS** -> goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.GoodieTargets.BuyPremiumAccount - **INHERITS** -> goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.GoodieTargets.PostBattle - **INHERITS** -> goodies.GoodieTargets.GoodieTargetVehicle (Runtime class __bases__)
- goodies.GoodieTargets.DropSkill - **INHERITS** -> goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.GoodieTargets.GoodieTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.GoodieTargets.GoodieTarget - **DECLARES_PROPERTY** -> goodies.GoodieTargets.GoodieTarget.limit (Runtime property descriptor)
- goodies.GoodieTargets.GoodieTarget - **DECLARES_PROPERTY** -> goodies.GoodieTargets.GoodieTarget.targetID (Runtime property descriptor)
- goodies.GoodieTargets.GoodieTargetAvatar - **INHERITS** -> goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)