# items.readers.shared_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.readers.shared_readers
- **Objects:** 54
- **Updated:** 2026-12-02 11:20:16

## Objects

### items.readers.shared_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/readers/shared_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "DeviceRepairMode", 
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "IS_UE_EDITOR", 
    "ITEM_DEFS_PATH", 
    "Math", 
    "ResMgr", 
    "_ALLOWED_EMBLEM_SLOTS", 
    "_ALLOWED_MISC_SLOTS", 
    "_ALLOWED_PROJECTION_DECALS_ANCHORS", 
    "_ALLOWED_SLOTS_ANCHORS", 
    "_CUSTOMIZATION_CONSTANTS_PATH", 
    "_HANGERS_PATH", 
    "_initCustomizationConstants", 
    "_initHangers", 
    "_logger", 
    "_readAttachmentSlot", 
    "_readCompatibleModels", 
    "_readCustomizationSlot", 
    "_readEmblemSlot", 
    "_readMiscSlot", 
    "_readProjectionDecalSlot", 
    "_readRepairSpeedLimiter", 
    "_refDefaultCamouflageAttribute", 
    "_verifyMatchingSlotSettings", 
    "_verifySlotId", 
    "_xml", 
    "absolute_import", 
    "c11n_constants", 
    "component_constants", 
    "customizationSlotTagsValidator", 
    "deepcopy", 
    "division", 
    "filter", 
    "getAttachmentHangingEffect", 
    "getAttachmentHangingEffects", 
    "getAttachmentSlotScale", 
    "getAttachmentSlotSizes", 
    "getCustomizationSlotIdRanges", 
    "getHangerFromId", 
    "getHangers", 
    "getTypeInfoByName", 
    "intern", 
    "logging", 
    "readAllowedTags", 
    "readBuilder", 
    "readBuilders", 
    "readCamouflage", 
    "readCustomizationSlots", 
    "readDeviceHealthParams", 
    "readEmblemSlots", 
    "readFloatPair", 
    "readLodDist", 
    "readLodSettings", 
    "readModelsSets", 
    "readObjectSlots", 
    "readOrderedTagsOrEmpty", 
    "readPrefabsSets", 
    "readSlotPrefabs", 
    "readSwingingSettings", 
    "readTags", 
    "readUserText", 
    "shared_components", 
    "typing"
  ]
}

### items.readers.shared_readers.DeviceRepairMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NORMAL", 
    "SLOWED", 
    "SUSPENDED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### items.readers.shared_readers.DeviceRepairMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.shared_readers.DeviceRepairMode"
}

**Additional Topics:** Battle Modes and Scenarios, Localization and Text

### items.readers.shared_readers.IS_BOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.readers.shared_readers.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### items.readers.shared_readers.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.readers.shared_readers.IS_UE_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.readers.shared_readers.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### items.readers.shared_readers._CUSTOMIZATION_CONSTANTS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs//customization/constants.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, File System and Packages, Hangar and Garage

### items.readers.shared_readers._HANGERS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs//customization/attachments/hangers.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### items.readers.shared_readers._initCustomizationConstants

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.readers.shared_readers._initHangers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers._logger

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

### items.readers.shared_readers._readAttachmentSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, subsection, slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers._readCompatibleModels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subsection, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### items.readers.shared_readers._readCustomizationSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, subsection, slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.readers.shared_readers._readEmblemSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, subsection, slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers._readMiscSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, subsection, slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers._readProjectionDecalSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, subsection, slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### items.readers.shared_readers._readRepairSpeedLimiter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.shared_readers._refDefaultCamouflageAttribute

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defaultCamo, attr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, XML and Game Configuration

### items.readers.shared_readers._verifyMatchingSlotSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items.readers.shared_readers._verifySlotId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, slotType, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.customizationSlotTagsValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.readers.shared_readers.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.filter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.shared_readers.filter.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.shared_readers.filter"
}

### items.readers.shared_readers.getAttachmentHangingEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (applyType, rarity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### items.readers.shared_readers.getAttachmentHangingEffects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### items.readers.shared_readers.getAttachmentSlotScale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (applyType, baseSize, selectedSize)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.getAttachmentSlotSizes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.getCustomizationSlotIdRanges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.readers.shared_readers.getHangerFromId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (id)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.getHangers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.getTypeInfoByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.intern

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

### items.readers.shared_readers.readAllowedTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.readBuilder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, builderType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.readBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, builderType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.readCamouflage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.readers.shared_readers.readCustomizationSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.readers.shared_readers.readDeviceHealthParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction

### items.readers.shared_readers.readEmblemSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.readFloatPair

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.readLodDist

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.readLodSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items.readers.shared_readers.readModelsSets

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### items.readers.shared_readers.readObjectSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.readOrderedTagsOrEmpty

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.readPrefabsSets

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, prefabsKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.readSlotPrefabs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.readSwingingSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items.readers.shared_readers.readTags

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.shared_readers.readUserText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

## Relationships

- items.readers.shared_readers - **IMPORTS** -> items.components.c11n_constants (Runtime module namespace reference)
- items.readers.shared_readers - **IMPORTS** -> Math (Runtime module namespace reference)
- items.readers.shared_readers.filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.shared_readers.filter - **DECLARES_METHOD** -> items.readers.shared_readers.filter.next (Runtime class dictionary)
- items.readers.shared_readers - **IMPORTS** -> items.components.shared_components (Runtime module namespace reference)
- items.readers.shared_readers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.readers.shared_readers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- items.readers.shared_readers - **IMPORTS** -> typing (Runtime module namespace reference)
- items.readers.shared_readers - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.readers.shared_readers - **IMPORTS** -> logging (Runtime module namespace reference)
- items.readers.shared_readers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.readers.shared_readers.DeviceRepairMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- items.readers.shared_readers.DeviceRepairMode - **DECLARES_METHOD** -> items.readers.shared_readers.DeviceRepairMode._member_type_ (Runtime class dictionary)