# gui.veh_post_progression.models.progression_step

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.veh_post_progression.models.progression_step
- **Objects:** 48
- **Updated:** 2026-12-02 11:17:46

## Objects

### gui.veh_post_progression.models.progression_step

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_post_progression/models/progression_step.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "Enum", 
    "ExtendedGuiItemEconomyCode", 
    "ExtendedMoney", 
    "PostProgressionStepItem", 
    "PostProgressionStepState", 
    "PurchaseCheckResult", 
    "PurchaseProvider", 
    "TreeStep", 
    "VALID_CHECK_RESULT", 
    "_STATE_TO_RESTRICTION", 
    "getActionModel", 
    "getPostProgressionPrice", 
    "typing", 
    "unique"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.Enum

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.ExtendedGuiItemEconomyCode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMPOUND_PRICE", 
    "MOD_PERSISTENT", 
    "MULTI_NOT_EMPTY", 
    "MULTI_NOT_EXISTS", 
    "MULTI_NOT_PURCHASED", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_FREE_XP", 
    "NOT_ENOUGH_VEH_XP", 
    "NOT_ENOUGH_XP", 
    "STEP_LOCKED", 
    "STEP_RECIEVED", 
    "STEP_RESTRICTED", 
    "XP_COMPOUND_PRICE"
  ], 
  "bases": [
    "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.progression_step.ExtendedMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.ExtendedMoney.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression_step.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.ExtendedMoney.isXPCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.ExtendedMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.ExtendedMoney.vehXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression_step.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.ExtendedMoney.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression_step.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_PostProgressionStepItem__action", 
    "_PostProgressionStepItem__descriptor", 
    "_PostProgressionStepItem__getState", 
    "_PostProgressionStepItem__getStateCheckResult", 
    "_PostProgressionStepItem__isRestricted", 
    "_PostProgressionStepItem__price", 
    "_PostProgressionStepItem__state", 
    "action", 
    "getDirections", 
    "getLevel", 
    "getNextStepIDs", 
    "getParentStepID", 
    "getParentStepIDs", 
    "getPosition", 
    "getPrice", 
    "getRestrictions", 
    "getState", 
    "getType", 
    "getUnlockStrategy", 
    "isLocked", 
    "isReceived", 
    "isRestricted", 
    "isUnlocked", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "stepID"
  ], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem._PostProgressionStepItem__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressionState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem._PostProgressionStepItem__getStateCheckResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.action

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getDirections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getNextStepIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getParentStepID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getParentStepIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getUnlockStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isRestricted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.mayPurchaseWithExchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.stepID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "LOCKED", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNLOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PostProgressionStepState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.PurchaseCheckResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.progression_step.PurchaseProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EXCHANGE_PROCESSORS", 
    "_PurchaseProvider__wallet", 
    "isEnoughMoney", 
    "mayConsume", 
    "mayConsumeWithExhange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.progression_step.PurchaseProvider.isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PurchaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.progression_step.PurchaseProvider.mayConsume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PurchaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.progression_step.PurchaseProvider.mayConsumeWithExhange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price, creditsRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.PurchaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.models.progression_step.TreeStep

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_readAction", 
    "action", 
    "addRequiredUnlock", 
    "directions", 
    "level", 
    "position", 
    "priceTag", 
    "readFromXML", 
    "requiredUnlocks", 
    "type", 
    "unlockStrategy", 
    "unlocks", 
    "vehicleFilter"
  ], 
  "bases": [
    "items.components.post_progression_components.SimpleItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.TreeStep._readAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, actionResolvers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.TreeStep"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.TreeStep.addRequiredUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.TreeStep"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.TreeStep.readFromXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.progression_step.TreeStep"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.VALID_CHECK_RESULT

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.getActionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parentStepID, stepActionInfo, progression)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.getPostProgressionPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.veh_post_progression.models.progression_step.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.veh_post_progression.models.progression_step.PostProgressionStepState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.PostProgressionStepState - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepState._member_type_ (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.purchase.PurchaseCheckResult (Instance found in module global namespace)
- gui.veh_post_progression.models.progression_step.PurchaseCheckResult - **INHERITS** -> gui.veh_post_progression.models.purchase.PurchaseCheckResult (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.Enum - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.Enum._member_type_ (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.Enum - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.Enum._convert (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.ExtendedMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression_step.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.models.progression_step.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression_step.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.models.progression_step.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression_step.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.models.progression_step.ExtendedGuiItemEconomyCode - **INHERITS** -> gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.TreeStep - **INHERITS** -> items.components.post_progression_components.SimpleItem (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.TreeStep - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.TreeStep.readFromXML (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.TreeStep - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.TreeStep._readAction (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.TreeStep - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.TreeStep.addRequiredUnlock (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **INHERITS** -> gui.veh_post_progression.models.purchase.PurchaseProvider (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getParentStepID (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getState (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem._PostProgressionStepItem__getState (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getParentStepIDs (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isReceived (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.mayPurchase (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem._PostProgressionStepItem__getStateCheckResult (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getDirections (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getUnlockStrategy (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.stepID (Runtime property descriptor)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getLevel (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getNextStepIDs (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isLocked (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getPosition (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getRestrictions (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isRestricted (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.action (Runtime property descriptor)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getType (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getPrice (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isUnlocked (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PostProgressionStepItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PurchaseProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.PurchaseProvider - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PurchaseProvider.mayConsumeWithExhange (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PurchaseProvider - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PurchaseProvider.mayConsume (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PurchaseProvider - **DECLARES_METHOD** -> gui.veh_post_progression.models.progression_step.PurchaseProvider.isEnoughMoney (Runtime class dictionary)