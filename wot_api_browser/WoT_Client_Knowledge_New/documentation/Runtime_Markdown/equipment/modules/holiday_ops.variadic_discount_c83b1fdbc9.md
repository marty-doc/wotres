# holiday_ops.variadic_discount

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.variadic_discount
- **Objects:** 38
- **Updated:** 2026-12-02 11:19:53

## Objects

### holiday_ops.variadic_discount

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/variadic_discount.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DiscountBonusModel", 
    "IItemsCache", 
    "VARIADIC_DISCOUNT_NAME", 
    "VariadicDiscount", 
    "_logger", 
    "absolute_import", 
    "createDiscountBonusModel", 
    "dependency", 
    "holiday_ops", 
    "logging", 
    "range", 
    "typing", 
    "updateSelectedVehicleForBonus", 
    "viewvalues"
  ]
}

### holiday_ops.variadic_discount.DiscountBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getDiscount", 
    "getLevel", 
    "getSelectedVehicle", 
    "getVariadicID", 
    "setDiscount", 
    "setLevel", 
    "setSelectedVehicle", 
    "setVariadicID"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops.variadic_discount.DiscountBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops.variadic_discount.DiscountBonusModel.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops.variadic_discount.DiscountBonusModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops.variadic_discount.DiscountBonusModel.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### holiday_ops.variadic_discount.DiscountBonusModel.getVariadicID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops.variadic_discount.DiscountBonusModel.setDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops.variadic_discount.DiscountBonusModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops.variadic_discount.DiscountBonusModel.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### holiday_ops.variadic_discount.DiscountBonusModel.setVariadicID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.DiscountBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops.variadic_discount.IItemsCache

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

### holiday_ops.variadic_discount.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.IItemsCache"
}

**Additional Topics:** Vehicles

### holiday_ops.variadic_discount.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.IItemsCache"
}

### holiday_ops.variadic_discount.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.IItemsCache"
}

### holiday_ops.variadic_discount.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.IItemsCache"
}

### holiday_ops.variadic_discount.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.IItemsCache"
}

### holiday_ops.variadic_discount.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.IItemsCache"
}

### holiday_ops.variadic_discount.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.IItemsCache"
}

**Additional Topics:** Client-Server Communication

### holiday_ops.variadic_discount.VARIADIC_DISCOUNT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

variadicDiscount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops.variadic_discount.VariadicDiscount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_VariadicDiscount__getVehicleDiscounts", 
    "_itemsCache", 
    "getDiscountValue", 
    "getID", 
    "getSelectedVehicle", 
    "getTankLevel", 
    "getVehiclesByDiscount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.variadic_discount.VariadicDiscount._VariadicDiscount__getVehicleDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount"
}

**Additional Topics:** Vehicles

### holiday_ops.variadic_discount.VariadicDiscount.getDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount"
}

### holiday_ops.variadic_discount.VariadicDiscount.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount"
}

### holiday_ops.variadic_discount.VariadicDiscount.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount"
}

**Additional Topics:** Vehicles

### holiday_ops.variadic_discount.VariadicDiscount.getTankLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount"
}

**Additional Topics:** Vehicles

### holiday_ops.variadic_discount.VariadicDiscount.getVehiclesByDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.VariadicDiscount"
}

**Additional Topics:** Vehicles

### holiday_ops.variadic_discount._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops.variadic_discount.createDiscountBonusModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops.variadic_discount.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### holiday_ops.variadic_discount.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.range"
}

### holiday_ops.variadic_discount.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.range"
}

### holiday_ops.variadic_discount.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.variadic_discount.range"
}

### holiday_ops.variadic_discount.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.range"
}

### holiday_ops.variadic_discount.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.range"
}

### holiday_ops.variadic_discount.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.variadic_discount.range"
}

### holiday_ops.variadic_discount.updateSelectedVehicleForBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### holiday_ops.variadic_discount.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.variadic_discount.VariadicDiscount - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.variadic_discount.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.variadic_discount.VariadicDiscount.getSelectedVehicle (Runtime class dictionary)
- holiday_ops.variadic_discount.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.variadic_discount.VariadicDiscount._VariadicDiscount__getVehicleDiscounts (Runtime class dictionary)
- holiday_ops.variadic_discount.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.variadic_discount.VariadicDiscount.getID (Runtime class dictionary)
- holiday_ops.variadic_discount.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.variadic_discount.VariadicDiscount.getVehiclesByDiscount (Runtime class dictionary)
- holiday_ops.variadic_discount.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.variadic_discount.VariadicDiscount.getTankLevel (Runtime class dictionary)
- holiday_ops.variadic_discount.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.variadic_discount.VariadicDiscount.getDiscountValue (Runtime class dictionary)
- holiday_ops.variadic_discount - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.variadic_discount.DiscountBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- holiday_ops.variadic_discount.DiscountBonusModel - **DECLARES_METHOD** -> holiday_ops.variadic_discount.DiscountBonusModel.getSelectedVehicle (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel - **DECLARES_METHOD** -> holiday_ops.variadic_discount.DiscountBonusModel.setLevel (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel - **DECLARES_METHOD** -> holiday_ops.variadic_discount.DiscountBonusModel.setDiscount (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel - **DECLARES_METHOD** -> holiday_ops.variadic_discount.DiscountBonusModel.getLevel (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel - **DECLARES_METHOD** -> holiday_ops.variadic_discount.DiscountBonusModel.getDiscount (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel - **DECLARES_METHOD** -> holiday_ops.variadic_discount.DiscountBonusModel.getVariadicID (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel - **DECLARES_METHOD** -> holiday_ops.variadic_discount.DiscountBonusModel.setSelectedVehicle (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel - **DECLARES_METHOD** -> holiday_ops.variadic_discount.DiscountBonusModel._initialize (Runtime class dictionary)
- holiday_ops.variadic_discount.DiscountBonusModel - **DECLARES_METHOD** -> holiday_ops.variadic_discount.DiscountBonusModel.setVariadicID (Runtime class dictionary)
- holiday_ops.variadic_discount - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.variadic_discount - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.variadic_discount.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- holiday_ops.variadic_discount.range - **DECLARES_METHOD** -> holiday_ops.variadic_discount.range.count (Runtime class dictionary)
- holiday_ops.variadic_discount.range - **DECLARES_METHOD** -> holiday_ops.variadic_discount.range.index (Runtime class dictionary)
- holiday_ops.variadic_discount.range - **DECLARES_PROPERTY** -> holiday_ops.variadic_discount.range.stop (Runtime property descriptor)
- holiday_ops.variadic_discount.range - **DECLARES_PROPERTY** -> holiday_ops.variadic_discount.range.start (Runtime property descriptor)
- holiday_ops.variadic_discount.range - **DECLARES_PROPERTY** -> holiday_ops.variadic_discount.range.step (Runtime property descriptor)
- holiday_ops.variadic_discount.range - **DECLARES_METHOD** -> holiday_ops.variadic_discount.range._newrange__getitem_slice (Runtime class dictionary)
- holiday_ops.variadic_discount.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.variadic_discount.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.variadic_discount.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.variadic_discount.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.variadic_discount.IItemsCache.items (Runtime property descriptor)
- holiday_ops.variadic_discount.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.variadic_discount.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.variadic_discount.IItemsCache - **DECLARES_METHOD** -> holiday_ops.variadic_discount.IItemsCache.update (Runtime class dictionary)
- holiday_ops.variadic_discount.IItemsCache - **DECLARES_METHOD** -> holiday_ops.variadic_discount.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.variadic_discount.IItemsCache - **DECLARES_METHOD** -> holiday_ops.variadic_discount.IItemsCache.init (Runtime class dictionary)
- holiday_ops.variadic_discount.IItemsCache - **DECLARES_METHOD** -> holiday_ops.variadic_discount.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.variadic_discount - **IMPORTS** -> holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops.variadic_discount - **IMPORTS** -> typing (Runtime module namespace reference)