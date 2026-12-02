# items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items
- **Objects:** 51
- **Updated:** 2026-12-02 11:20:02

## Objects

### items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 84, 
  "attribute_names": [
    "EQUIPMENT_TYPES", 
    "EQUIPMENT_TYPE_NAMES", 
    "HEAL_GROUP_HEAL_POINT", 
    "HEAL_GROUP_HOT", 
    "IS_CLIENT", 
    "ITEM_DEFS_PATH", 
    "ITEM_OPERATION", 
    "ITEM_TYPES", 
    "ITEM_TYPE_INDICES", 
    "ITEM_TYPE_NAMES", 
    "ItemsPrices", 
    "PREDEFINED_HEAL_GROUPS", 
    "ResMgr", 
    "SIMPLE_ITEM_TYPE_INDICES", 
    "SIMPLE_ITEM_TYPE_NAMES", 
    "SoftException", 
    "UNDEFINED_ITEM_CD", 
    "VEHICLE_COMPONENT_TYPE_INDICES", 
    "VEHICLE_COMPONENT_TYPE_NAMES", 
    "VehicleDescrCrew", 
    "_g_itemTypes", 
    "_readItemTypes", 
    "_xml", 
    "abilities_manager", 
    "absolute_import", 
    "allianceFromVehicleCD", 
    "artefacts", 
    "artefacts_helpers", 
    "attributes_helpers", 
    "avatars", 
    "badges_common", 
    "basic_item", 
    "battle_royale", 
    "clearXMLCache", 
    "combined_crew_skill", 
    "common_extras", 
    "components", 
    "crew_junk_convert_helper", 
    "customization_slot_tags_validator", 
    "customizations", 
    "decodeEnum", 
    "descr_modify_attrs", 
    "descr_modify_attrs_allowed", 
    "filterIntCDsByItemType", 
    "getTypeInfoByIndex", 
    "getTypeInfoByName", 
    "getTypeOfCompactDescr", 
    "getVehicleAlliance", 
    "i18n", 
    "init", 
    "intern", 
    "isFromSameAlliance", 
    "item_price", 
    "long", 
    "makeIntCompactDescrByID", 
    "named_vector", 
    "nations", 
    "params_utils", 
    "parseIntCompactDescr", 
    "passports", 
    "perks", 
    "readers", 
    "reduce", 
    "special_crew", 
    "stun", 
    "tankman_flags", 
    "tankmen", 
    "tankmen_cfg", 
    "type_traits", 
    "typing", 
    "unpackByte", 
    "utils", 
    "vehicle_items", 
    "vehicle_mechanics_types", 
    "vehicles", 
    "viewitems", 
    "writers"
  ]
}

### items.EQUIPMENT_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### items.HEAL_GROUP_HEAL_POINT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### items.HEAL_GROUP_HOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

101

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### items.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### items.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### items.ITEM_OPERATION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "UPGRADE"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### items.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### items.ITEM_TYPE_INDICES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### items.ItemsPrices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_tuplePrice", 
    "copy", 
    "get", 
    "getCrystalPrice", 
    "getPrice", 
    "getPrices", 
    "getSpecialItemPrices", 
    "hasPriceIn", 
    "intersect", 
    "items", 
    "override", 
    "tryGetPrice", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.ItemsPrices._tuplePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (priceInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.getCrystalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.getPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.getSpecialItemPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.hasPriceIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.intersect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.override

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.tryGetPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ItemsPrices"
}

### items.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### items.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ResMgr"
}

**Additional Topics:** Resources and Configuration

### items.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ResMgr"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### items.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ResMgr"
}

**Additional Topics:** Resources and Configuration

### items.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ResMgr"
}

**Additional Topics:** Resources and Configuration, File System and Packages, XML and Game Configuration

### items.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.ResMgr"
}

**Additional Topics:** Resources and Configuration

### items.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### items.UNDEFINED_ITEM_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### items._readItemTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.allianceFromVehicleCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.clearXMLCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.decodeEnum

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, enum)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.filterIntCDsByItemType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCDs, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.getTypeInfoByIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.getTypeInfoByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.getTypeOfCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.getVehicleAlliance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.init

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.isFromSameAlliance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeCD1, typeCD2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.long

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

**Additional Topics:** Localization and Text

### items.long.bit_length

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
  "owner_class": "items.long"
}

### items.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.long"
}

### items.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.reduce

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.unpackByte

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (char)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- items - **IMPORTS** -> items.params_utils (Runtime module namespace reference)
- items - **IMPORTS** -> items.passports (Runtime module namespace reference)
- items - **IMPORTS** -> items.item_price (Runtime module namespace reference)
- items - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- items.ItemsPrices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices._tuplePrice (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.get (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.update (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.hasPriceIn (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.tryGetPrice (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.copy (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.getPrices (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.items (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.getCrystalPrice (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.getSpecialItemPrices (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.intersect (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.override (Runtime class dictionary)
- items.ItemsPrices - **DECLARES_METHOD** -> items.ItemsPrices.getPrice (Runtime class dictionary)
- items - **IMPORTS** -> items.utils (Runtime module namespace reference)
- items - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- items - **IMPORTS** -> items.descr_modify_attrs (Runtime module namespace reference)
- items.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.long - **DECLARES_METHOD** -> items.long.conjugate (Runtime class dictionary)
- items.long - **DECLARES_METHOD** -> items.long.bit_length (Runtime class dictionary)
- items - **IMPORTS** -> items.special_crew (Runtime module namespace reference)
- items - **IMPORTS** -> items.combined_crew_skill (Runtime module namespace reference)
- items - **IMPORTS** -> items.customization_slot_tags_validator (Runtime module namespace reference)
- items - **IMPORTS** -> items.battle_royale (Runtime module namespace reference)
- items - **IMPORTS** -> items.abilities_manager (Runtime module namespace reference)
- items - **IMPORTS** -> items.basic_item (Runtime module namespace reference)
- items - **IMPORTS** -> items.common_extras (Runtime module namespace reference)
- items - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- items - **IMPORTS** -> items.type_traits (Runtime module namespace reference)
- items - **IMPORTS** -> items.tankman_flags (Runtime module namespace reference)
- items - **IMPORTS** -> typing (Runtime module namespace reference)
- items - **IMPORTS** -> items.named_vector (Runtime module namespace reference)
- items - **IMPORTS** -> items.stun (Runtime module namespace reference)
- items - **IMPORTS** -> items.tankmen_cfg (Runtime module namespace reference)
- items - **IMPORTS** -> items.crew_junk_convert_helper (Runtime module namespace reference)
- items - **IMPORTS** -> items.descr_modify_attrs_allowed (Runtime module namespace reference)
- items - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items - **IMPORTS** -> items.badges_common (Runtime module namespace reference)
- items - **IMPORTS** -> items.VehicleDescrCrew (Runtime module namespace reference)
- items - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- items - **IMPORTS** -> items.attributes_helpers (Runtime module namespace reference)
- items - **IMPORTS** -> items.artefacts (Runtime module namespace reference)
- items.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items - **IMPORTS** -> items.vehicle_items (Runtime module namespace reference)
- items - **IMPORTS** -> items.readers (Runtime module namespace reference)
- items - **IMPORTS** -> items.customizations (Runtime module namespace reference)
- items - **IMPORTS** -> items.avatars (Runtime module namespace reference)
- items.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.ResMgr - **DECLARES_METHOD** -> items.ResMgr.isInCache (Runtime class dictionary)
- items.ResMgr - **DECLARES_METHOD** -> items.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- items.ResMgr - **DECLARES_METHOD** -> items.ResMgr.openSection (Runtime class dictionary)
- items.ResMgr - **DECLARES_METHOD** -> items.ResMgr.purge (Runtime class dictionary)
- items.ResMgr - **DECLARES_METHOD** -> items.ResMgr.addToCache (Runtime class dictionary)
- items - **IMPORTS** -> nations (Runtime module namespace reference)
- items - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- items - **IMPORTS** -> items.perks (Runtime module namespace reference)
- items - **IMPORTS** -> items.artefacts_helpers (Runtime module namespace reference)
- items - **IMPORTS** -> items.vehicle_mechanics_types (Runtime module namespace reference)
- items - **IMPORTS** -> items.components (Runtime module namespace reference)
- items - **IMPORTS** -> items.writers (Runtime module namespace reference)