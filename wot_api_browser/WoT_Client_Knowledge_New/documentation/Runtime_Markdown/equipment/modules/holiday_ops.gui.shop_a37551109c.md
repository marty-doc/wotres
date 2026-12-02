# holiday_ops.gui.shop

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.shop
- **Objects:** 15
- **Updated:** 2026-12-02 11:19:41

## Objects

### holiday_ops.gui.shop

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/shop.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ConstInjector", 
    "GoldPurchaseReason", 
    "HOGoldPurchaseReason", 
    "Source", 
    "_getParams", 
    "absolute_import", 
    "registerShopBuyGold", 
    "showBuyGoldForMasteryReward", 
    "showBuyGoldForPet", 
    "showBuyGoldForSack", 
    "showBuyGoldWebOverlay"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### holiday_ops.gui.shop.ConstInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### holiday_ops.gui.shop.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shop.ConstInjector"
}

**Additional Topics:** User Interface, Store and Purchases

### holiday_ops.gui.shop.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shop.ConstInjector"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### holiday_ops.gui.shop.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shop.ConstInjector"
}

**Additional Topics:** User Interface, Store and Purchases

### holiday_ops.gui.shop.GoldPurchaseReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_PASS", 
    "BATTLE_PASS_LEVELS", 
    "BERTH", 
    "BUNDLE", 
    "CREW", 
    "CUSTOMIZATION", 
    "EQUIPMENT", 
    "MASTERY_REWARD", 
    "PERSONAL_RESERVES", 
    "PET", 
    "RENT", 
    "SACK", 
    "SLOT", 
    "VEHICLE", 
    "XP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases, User Interface

### holiday_ops.gui.shop.HOGoldPurchaseReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MASTERY_REWARD", 
    "PET", 
    "SACK", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.shop.GoldPurchaseReason", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Store and Purchases, User Interface

### holiday_ops.gui.shop.HOGoldPurchaseReason._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shop.HOGoldPurchaseReason"
}

**Additional Topics:** Store and Purchases, User Interface

### holiday_ops.gui.shop.Source

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "EXTERNAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### holiday_ops.gui.shop._getParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### holiday_ops.gui.shop.registerShopBuyGold

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### holiday_ops.gui.shop.showBuyGoldForMasteryReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### holiday_ops.gui.shop.showBuyGoldForPet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### holiday_ops.gui.shop.showBuyGoldForSack

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### holiday_ops.gui.shop.showBuyGoldWebOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- holiday_ops.gui.shop.GoldPurchaseReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.shop.HOGoldPurchaseReason - **INHERITS** -> gui.shop.GoldPurchaseReason (Runtime class __bases__)
- holiday_ops.gui.shop.HOGoldPurchaseReason - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.gui.shop.HOGoldPurchaseReason - **DECLARES_METHOD** -> holiday_ops.gui.shop.HOGoldPurchaseReason._const_type (Runtime class dictionary)
- holiday_ops.gui.shop.Source - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.shop.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.shop.ConstInjector - **DECLARES_METHOD** -> holiday_ops.gui.shop.ConstInjector._isEligible (Runtime class dictionary)
- holiday_ops.gui.shop.ConstInjector - **DECLARES_METHOD** -> holiday_ops.gui.shop.ConstInjector.inject (Runtime class dictionary)
- holiday_ops.gui.shop.ConstInjector - **DECLARES_METHOD** -> holiday_ops.gui.shop.ConstInjector.getExtraAttrs (Runtime class dictionary)