# web.web_client_api.vehicles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.vehicles
- **Objects:** 49
- **Updated:** 2026-12-02 11:23:49

## Objects

### web.web_client_api.vehicles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/vehicles/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "DismountEnhancementProcessor", 
    "Field", 
    "IItemsCache", 
    "ItemsWebApiMixin", 
    "SetEnhancementProcessor", 
    "VehiclesWebApi", 
    "W2CSchema", 
    "_VehicleEnhancementDismountSchema", 
    "_VehicleEnhancementEquipSchema", 
    "_VehicleInfoSchema", 
    "absolute_import", 
    "dependency", 
    "long", 
    "nations", 
    "params", 
    "vehicles", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.DismountEnhancementProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.vehicles.DismountEnhancementProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.DismountEnhancementProcessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration, Vehicles

### web.web_client_api.vehicles.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.Field"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.Field"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_ItemsWebApiMixin__collectBoosters", 
    "_ItemsWebApiMixin__collectCrew", 
    "_ItemsWebApiMixin__collectGuiItems", 
    "_ItemsWebApiMixin__collectInstalledEnhancements", 
    "_ItemsWebApiMixin__collectInventoryEnhancements", 
    "_ItemsWebApiMixin__collectItems", 
    "_ItemsWebApiMixin__collectPremiumPacks", 
    "_ItemsWebApiMixin__getCompatVehicles", 
    "_ItemsWebApiMixin__getFittedVehicles", 
    "_ItemsWebApiMixin__getFormatter", 
    "_ItemsWebApiMixin__getItemByCD", 
    "_ItemsWebApiMixin__goodiesCache", 
    "_ItemsWebApiMixin__itemsCache", 
    "_ItemsWebApiMixin__makeFormatterKey", 
    "getItemByCD", 
    "getItems", 
    "getItemsByCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectGuiItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectInstalledEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectInventoryEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectPremiumPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getCompatVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getFittedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getItemByCD

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__makeFormatterKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.ItemsWebApiMixin.getItemsByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.SetEnhancementProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### web.web_client_api.vehicles.SetEnhancementProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.SetEnhancementProcessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration, Vehicles

### web.web_client_api.vehicles.VehiclesWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_VehiclesWebApi__getAvgDamageShells", 
    "_VehiclesWebApi__getPiercingPowerShells", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "dismountVehicleEnhancement", 
    "getHandlers", 
    "itemsCache", 
    "setVehicleEnhancement", 
    "vehicleInfo", 
    "vehicleParams", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Penetration and Ricochets, Vehicles

### web.web_client_api.vehicles.VehiclesWebApi.dismountVehicleEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.VehiclesWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### web.web_client_api.vehicles.VehiclesWebApi.setVehicleEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.VehiclesWebApi.vehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.vehicles.VehiclesWebApi.vehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles._VehicleEnhancementDismountSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "slot", 
    "vehicle_int_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles._VehicleEnhancementEquipSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "enhancement_id", 
    "slot", 
    "vehicle_int_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles._VehicleInfoSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "vehicle_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.vehicles.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### web.web_client_api.vehicles.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.long"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.vehicles.long"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.vehicles.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- web.web_client_api.vehicles.DismountEnhancementProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- web.web_client_api.vehicles.DismountEnhancementProcessor - **DECLARES_METHOD** -> web.web_client_api.vehicles.DismountEnhancementProcessor._request (Runtime class dictionary)
- web.web_client_api.vehicles.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.vehicles.Field - **DECLARES_METHOD** -> web.web_client_api.vehicles.Field.hasType (Runtime class dictionary)
- web.web_client_api.vehicles.Field - **DECLARES_METHOD** -> web.web_client_api.vehicles.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.vehicles.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.vehicles - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.vehicles.VehiclesWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.vehicles.VehiclesWebApi - **INHERITS** -> web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- web.web_client_api.vehicles.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.vehicles.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.vehicles.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.vehicles.VehiclesWebApi.dismountVehicleEnhancement (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.vehicles.VehiclesWebApi.vehicleParams (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.vehicles.VehiclesWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.vehicles.VehiclesWebApi.setVehicleEnhancement (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi - **DECLARES_METHOD** -> web.web_client_api.vehicles.VehiclesWebApi.vehicleInfo (Runtime class dictionary)
- web.web_client_api.vehicles - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- web.web_client_api.vehicles.SetEnhancementProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- web.web_client_api.vehicles.SetEnhancementProcessor - **DECLARES_METHOD** -> web.web_client_api.vehicles.SetEnhancementProcessor._request (Runtime class dictionary)
- web.web_client_api.vehicles.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.vehicles.long - **DECLARES_METHOD** -> web.web_client_api.vehicles.long.conjugate (Runtime class dictionary)
- web.web_client_api.vehicles.long - **DECLARES_METHOD** -> web.web_client_api.vehicles.long.bit_length (Runtime class dictionary)
- web.web_client_api.vehicles - **IMPORTS** -> nations (Runtime module namespace reference)
- web.web_client_api.vehicles._VehicleEnhancementEquipSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.vehicles - **IMPORTS** -> gui.shared.items_parameters.params (Runtime module namespace reference)
- web.web_client_api.vehicles._VehicleEnhancementDismountSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.vehicles.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.vehicles.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.vehicles.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.vehicles.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.vehicles.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.vehicles.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.vehicles.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.vehicles.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.vehicles.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.vehicles.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.vehicles.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.vehicles.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.vehicles.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.vehicles.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.vehicles.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.vehicles._VehicleInfoSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.vehicles.ItemsWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getFormatter (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectItems (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin.getItems (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__makeFormatterKey (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectCrew (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getItemByCD (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectInstalledEnhancements (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getFittedVehicles (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getCompatVehicles (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectInventoryEnhancements (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectBoosters (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin.getItemsByCD (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectGuiItems (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin.getItemByCD (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectPremiumPacks (Runtime class dictionary)