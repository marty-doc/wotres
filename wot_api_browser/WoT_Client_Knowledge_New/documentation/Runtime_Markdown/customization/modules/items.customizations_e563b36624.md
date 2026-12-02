# items.customizations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/items.customizations
- **Objects:** 139
- **Updated:** 2026-12-02 11:20:13

## Objects

### items.customizations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/customizations.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 89, 
  "attribute_names": [
    "ApplyArea", 
    "AttachmentComponent", 
    "CamouflageComponent", 
    "ComponentBinDeserializer", 
    "ComponentXmlDeserializer", 
    "CustomizationOutfit", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DecalComponent", 
    "Dict", 
    "EMPTY_ITEM_ID", 
    "EmptyComponent", 
    "FieldFlags", 
    "FieldType", 
    "FieldTypes", 
    "IS_BASEAPP", 
    "IS_CELLAPP", 
    "InsigniaComponent", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "MAX_ATTACHMENTS", 
    "MAX_STAT_TRACKERS", 
    "MAX_USERS_PROJECTION_DECALS", 
    "NamedVector", 
    "Optional", 
    "OutfitLogEntry", 
    "PaintComponent", 
    "PersonalNumberComponent", 
    "ProjectionDecalComponent", 
    "SeasonType", 
    "SequenceComponent", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "SerializationException", 
    "SoftException", 
    "StatTrackerComponent", 
    "TYPE_CHECKING", 
    "TypeVar", 
    "_CUSTOMIZATION_CLASSES", 
    "_clamp", 
    "_clamp16", 
    "_unclamp", 
    "_unclamp16", 
    "absolute_import", 
    "applyAreaEnumField", 
    "arrayField", 
    "base64compat", 
    "checkItemInCompDescr", 
    "cn", 
    "copy", 
    "createNationalEmblemComponents", 
    "customArrayField", 
    "customFieldType", 
    "decodeEnum", 
    "division", 
    "getAllItemsFromOutfit", 
    "getBattleOutfit", 
    "getEditorOnlySection", 
    "getHullCamouflageCd", 
    "getNationalEmblemsOutfit", 
    "getOutfitType", 
    "getVehicleOutfit", 
    "intArrayField", 
    "intField", 
    "isEditedStyle", 
    "makeCompDescr", 
    "makeLogOutfitValues", 
    "optionsEnumField", 
    "parseBattleOutfit", 
    "parseC11sComponentDescr", 
    "parseCompDescr", 
    "parseOutfitDescr", 
    "round_py2_style_int", 
    "strField", 
    "vehicles", 
    "viewitems", 
    "xmlOnlyApplyAreaEnumField", 
    "xmlOnlyFloatArrayField", 
    "xmlOnlyFloatField", 
    "xmlOnlyIntField", 
    "xmlOnlyTagsField", 
    "xrange"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.ApplyArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ApplyArea"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.AttachmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "customType", 
    "fields", 
    "id", 
    "isRotated", 
    "rotated", 
    "scaleFactorId", 
    "setScaleFactorId", 
    "slotId"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.AttachmentComponent.isRotated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.AttachmentComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.AttachmentComponent.setScaleFactorId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemScaleFactorId, slotScaleFactorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.AttachmentComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.CamouflageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "palette", 
    "patternSize", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### items.customizations.CamouflageComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CamouflageComponent"
}

### items.customizations.ComponentBinDeserializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ComponentBinDeserializer__decodeArray", 
    "_ComponentBinDeserializer__decodeCustomType", 
    "_ComponentBinDeserializer__decodeString", 
    "decode", 
    "hasItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, k, path, next, wanted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ComponentBinDeserializer.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ComponentBinDeserializer.hasItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, path, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ComponentXmlDeserializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ComponentXmlDeserializer__decodeArray", 
    "_ComponentXmlDeserializer__decodeCustomType", 
    "_ComponentXmlDeserializer__decodeEnum", 
    "customTypes", 
    "decode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, ctx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ComponentXmlDeserializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, customType, ctx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ComponentXmlDeserializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, enum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ComponentXmlDeserializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ComponentXmlDeserializer.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ComponentXmlDeserializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.CustomizationOutfit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "applyAreaBitmaskToDict", 
    "applyDiff", 
    "attachments", 
    "camouflages", 
    "countComponents", 
    "customType", 
    "decals", 
    "dismountComponents", 
    "dismountUnsuitableComponents", 
    "empty", 
    "fields", 
    "getDiff", 
    "getGunInsignias", 
    "getInvisibilityCamouflageId", 
    "insignias", 
    "makeCompDescr", 
    "modifications", 
    "paints", 
    "personal_numbers", 
    "projection_decals", 
    "removeComponent", 
    "removeComponents", 
    "sequences", 
    "serial_number", 
    "shrinkAreaBitmask", 
    "slotIdToDict", 
    "stat_trackers", 
    "styleId", 
    "styleProgressionLevel", 
    "wipe"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.CustomizationOutfit.applyAreaBitmaskToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.CustomizationOutfit.applyDiff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.CustomizationOutfit.countComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.CustomizationOutfit.dismountComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.CustomizationOutfit.dismountUnsuitableComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, oldVehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.CustomizationOutfit.empty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.CustomizationOutfit.getDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.CustomizationOutfit.getGunInsignias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.CustomizationOutfit.getInvisibilityCamouflageId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Detection and Visibility

### items.customizations.CustomizationOutfit.makeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.CustomizationOutfit.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.CustomizationOutfit.removeComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.CustomizationOutfit.shrinkAreaBitmask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.CustomizationOutfit.slotIdToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.CustomizationOutfit.wipe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.DecalComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "progressionLevel", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.DecalComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.DecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.Dict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.EMPTY_ITEM_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22222

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.EmptyComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.FieldFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "DEPRECATED", 
    "NONE", 
    "NON_BIN", 
    "NON_SERIALIZABLE", 
    "NON_XML", 
    "SAVE_AS_EDITOR_ONLY", 
    "SAVE_AS_STRING", 
    "WEAK_EQUAL_IGNORED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.FieldFlags._member_type_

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
  "owner_class": "items.customizations.FieldFlags"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### items.customizations.FieldType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FieldType(type, default, flags)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "default", 
    "flags", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.FieldType._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.FieldType"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.FieldType._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FieldType object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.FieldType"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.FieldType._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FieldType object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.FieldType"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.FieldType.default

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.FieldType"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.FieldType.flags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.FieldType"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.FieldType.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.FieldType"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.FieldTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "APPLY_AREA_ENUM", 
    "CUSTOM_TYPE_OFFSET", 
    "FLOAT", 
    "OPTIONS_ENUM", 
    "STRING", 
    "TAGS", 
    "TYPED_ARRAY", 
    "VARINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.IS_BASEAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage

### items.customizations.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage

### items.customizations.InsigniaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "isGunInsignia"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.InsigniaComponent.isGunInsignia

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.InsigniaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### items.customizations.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.MAX_ATTACHMENTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.MAX_STAT_TRACKERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicle Physics and Movement

### items.customizations.MAX_USERS_PROJECTION_DECALS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.NamedVector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [], 
  "bases": [
    "collections.defaultdict"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.OutfitLogEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_OutfitLogEntry__getAttachmentsData", 
    "_OutfitLogEntry__getCamouflageCd", 
    "_OutfitLogEntry__getDecalCd", 
    "_OutfitLogEntry__getItemCompDescr", 
    "_OutfitLogEntry__getItemCompDescrWithProgression", 
    "_OutfitLogEntry__getPaintCd", 
    "_OutfitLogEntry__getPersonalNumberCd", 
    "_OutfitLogEntry__getPersonalNumberData", 
    "_OutfitLogEntry__getProjectionDecalData", 
    "_OutfitLogEntry__getStatTrackersData", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.OutfitLogEntry._OutfitLogEntry__getAttachmentsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.OutfitLogEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.OutfitLogEntry._OutfitLogEntry__getCamouflageCd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.OutfitLogEntry"
}

### items.customizations.OutfitLogEntry._OutfitLogEntry__getDecalCd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.OutfitLogEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.OutfitLogEntry._OutfitLogEntry__getItemCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (storage, area, cdFormatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.OutfitLogEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.OutfitLogEntry._OutfitLogEntry__getItemCompDescrWithProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (storage, area, cdFormatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.OutfitLogEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### items.customizations.OutfitLogEntry._OutfitLogEntry__getPaintCd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.OutfitLogEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.OutfitLogEntry._OutfitLogEntry__getPersonalNumberCd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.OutfitLogEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.OutfitLogEntry._OutfitLogEntry__getPersonalNumberData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.OutfitLogEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.OutfitLogEntry._OutfitLogEntry__getProjectionDecalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.OutfitLogEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.OutfitLogEntry._OutfitLogEntry__getStatTrackersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.OutfitLogEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicle Physics and Movement

### items.customizations.OutfitLogEntry.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.OutfitLogEntry"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.PaintComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.PaintComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.PaintComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.PersonalNumberComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "isFilled", 
    "number", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.PersonalNumberComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.PersonalNumberComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.PersonalNumberComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.PersonalNumberComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ProjectionDecalComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "customType", 
    "doubleSided", 
    "fields", 
    "id", 
    "isFilled", 
    "isMirroredHorizontally", 
    "isMirroredVertically", 
    "matchingTag", 
    "options", 
    "position", 
    "preview", 
    "progressionLevel", 
    "rotation", 
    "scale", 
    "scaleFactorId", 
    "showOn", 
    "slotId", 
    "tags", 
    "tintColor"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ProjectionDecalComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ProjectionDecalComponent.isMirroredHorizontally

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.ProjectionDecalComponent.isMirroredVertically

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.ProjectionDecalComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### items.customizations.ProjectionDecalComponent.matchingTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.customizations.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.SeasonType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### items.customizations.SequenceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "customType", 
    "fields", 
    "id", 
    "slotId"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.SerializableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SerializableComponent__eq", 
    "_SerializableComponent__writeStr", 
    "copy", 
    "customType", 
    "fields", 
    "isFilled", 
    "preview", 
    "to_dict", 
    "weak_eq"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.SerializableComponentChildType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.SerializationException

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### items.customizations.SoftException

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### items.customizations.StatTrackerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "customType", 
    "fields", 
    "id", 
    "slotId"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.TypeVar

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.TypeVar._get_type_vars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tvars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.customizations.TypeVar"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations._clamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, minValue, maxValue, limit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations._clamp16

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, minValue, maxValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations._unclamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, minValue, maxValue, limit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations._unclamp16

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, minValue, maxValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.applyAreaEnumField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.arrayField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.checkItemInCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, customizationElementCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.createNationalEmblemComponents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.customArrayField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.customFieldType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.decodeEnum

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, enum)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.getAllItemsFromOutfit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.getBattleOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (getter, vehType, arenaKind, bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### items.customizations.getEditorOnlySection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### items.customizations.getHullCamouflageCd

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfitDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.customizations.getNationalEmblemsOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.getOutfitType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaKind, bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.getVehicleOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfits, vehTypeDescr, outfitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### items.customizations.intArrayField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=, flags=FieldFlags.NONE)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.intField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0, nonXml=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.isEditedStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.makeCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customizationItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.makeLogOutfitValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfitDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.optionsEnumField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.parseBattleOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, cache, arenaKind)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### items.customizations.parseC11sComponentDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customizationElementCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.parseCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customizationElementCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.parseOutfitDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfitDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.strField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### items.customizations.xmlOnlyApplyAreaEnumField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0, flags=FieldFlags.NONE)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.xmlOnlyFloatArrayField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.xmlOnlyFloatField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.xmlOnlyIntField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.xmlOnlyTagsField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customizations.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- items.customizations - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items.customizations.TypeVar - **INHERITS** -> typing._TypingBase (Runtime class __bases__)
- items.customizations.TypeVar - **DECLARES_METHOD** -> items.customizations.TypeVar._get_type_vars (Runtime class dictionary)
- items.customizations - **IMPORTS** -> items.components.c11n_components (Runtime module namespace reference)
- items.customizations.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.customizations.ComponentXmlDeserializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.customizations.ComponentXmlDeserializer - **DECLARES_METHOD** -> items.customizations.ComponentXmlDeserializer.decode (Runtime class dictionary)
- items.customizations.ComponentXmlDeserializer - **DECLARES_METHOD** -> items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType (Runtime class dictionary)
- items.customizations.ComponentXmlDeserializer - **DECLARES_METHOD** -> items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum (Runtime class dictionary)
- items.customizations.ComponentXmlDeserializer - **DECLARES_METHOD** -> items.customizations.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray (Runtime class dictionary)
- items.customizations.FieldTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.customizations.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.customizations.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.customizations.Dict - **DECLARES_METHOD** -> items.customizations.Dict._gorg (Runtime class dictionary)
- items.customizations.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.customizations.InsigniaComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.InsigniaComponent - **DECLARES_METHOD** -> items.customizations.InsigniaComponent.isGunInsignia (Runtime class dictionary)
- items.customizations.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.customizations.SeasonType - **DECLARES_METHOD** -> items.customizations.SeasonType.fromArenaKind (Runtime class dictionary)
- items.customizations.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.customizations.SerializableComponent - **DECLARES_METHOD** -> items.customizations.SerializableComponent.weak_eq (Runtime class dictionary)
- items.customizations.SerializableComponent - **DECLARES_METHOD** -> items.customizations.SerializableComponent.to_dict (Runtime class dictionary)
- items.customizations.SerializableComponent - **DECLARES_METHOD** -> items.customizations.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- items.customizations.SerializableComponent - **DECLARES_METHOD** -> items.customizations.SerializableComponent.isFilled (Runtime class dictionary)
- items.customizations.SerializableComponent - **DECLARES_METHOD** -> items.customizations.SerializableComponent.copy (Runtime class dictionary)
- items.customizations.SerializableComponent - **DECLARES_METHOD** -> items.customizations.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- items.customizations.NamedVector - **INHERITS** -> collections.defaultdict (Runtime class __bases__)
- items.customizations - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- items.customizations.CustomizationOutfit - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.removeComponents (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.countComponents (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.removeComponent (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.wipe (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.applyDiff (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- items.customizations.CustomizationOutfit - **DECLARES_PROPERTY** -> items.customizations.CustomizationOutfit.empty (Runtime property descriptor)
- items.customizations.CustomizationOutfit - **DECLARES_METHOD** -> items.customizations.CustomizationOutfit.getDiff (Runtime class dictionary)
- items.customizations.ProjectionDecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.ProjectionDecalComponent - **DECLARES_PROPERTY** -> items.customizations.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- items.customizations.ProjectionDecalComponent - **DECLARES_METHOD** -> items.customizations.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- items.customizations.ProjectionDecalComponent - **DECLARES_METHOD** -> items.customizations.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- items.customizations.ProjectionDecalComponent - **DECLARES_METHOD** -> items.customizations.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- items.customizations.AttachmentComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.AttachmentComponent - **DECLARES_METHOD** -> items.customizations.AttachmentComponent.setScaleFactorId (Runtime class dictionary)
- items.customizations.AttachmentComponent - **DECLARES_PROPERTY** -> items.customizations.AttachmentComponent.isRotated (Runtime property descriptor)
- items.customizations.SequenceComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.DecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.DecalComponent - **DECLARES_METHOD** -> items.customizations.DecalComponent.toDict (Runtime class dictionary)
- items.customizations.OutfitLogEntry - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.customizations.OutfitLogEntry - **DECLARES_METHOD** -> items.customizations.OutfitLogEntry._OutfitLogEntry__getDecalCd (Runtime class dictionary)
- items.customizations.OutfitLogEntry - **DECLARES_METHOD** -> items.customizations.OutfitLogEntry._OutfitLogEntry__getItemCompDescr (Runtime class dictionary)
- items.customizations.OutfitLogEntry - **DECLARES_METHOD** -> items.customizations.OutfitLogEntry._OutfitLogEntry__getCamouflageCd (Runtime class dictionary)
- items.customizations.OutfitLogEntry - **DECLARES_METHOD** -> items.customizations.OutfitLogEntry._OutfitLogEntry__getAttachmentsData (Runtime class dictionary)
- items.customizations.OutfitLogEntry - **DECLARES_METHOD** -> items.customizations.OutfitLogEntry._OutfitLogEntry__getPaintCd (Runtime class dictionary)
- items.customizations.OutfitLogEntry - **DECLARES_METHOD** -> items.customizations.OutfitLogEntry._OutfitLogEntry__getPersonalNumberData (Runtime class dictionary)
- items.customizations.OutfitLogEntry - **DECLARES_METHOD** -> items.customizations.OutfitLogEntry._OutfitLogEntry__getProjectionDecalData (Runtime class dictionary)
- items.customizations.OutfitLogEntry - **DECLARES_METHOD** -> items.customizations.OutfitLogEntry.toDict (Runtime class dictionary)
- items.customizations.OutfitLogEntry - **DECLARES_METHOD** -> items.customizations.OutfitLogEntry._OutfitLogEntry__getItemCompDescrWithProgression (Runtime class dictionary)
- items.customizations.OutfitLogEntry - **DECLARES_METHOD** -> items.customizations.OutfitLogEntry._OutfitLogEntry__getStatTrackersData (Runtime class dictionary)
- items.customizations.OutfitLogEntry - **DECLARES_METHOD** -> items.customizations.OutfitLogEntry._OutfitLogEntry__getPersonalNumberCd (Runtime class dictionary)
- items.customizations.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.customizations.FieldFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- items.customizations.FieldFlags - **DECLARES_METHOD** -> items.customizations.FieldFlags._member_type_ (Runtime class dictionary)
- items.customizations.PersonalNumberComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.PersonalNumberComponent - **DECLARES_METHOD** -> items.customizations.PersonalNumberComponent.isFilled (Runtime class dictionary)
- items.customizations.PersonalNumberComponent - **DECLARES_METHOD** -> items.customizations.PersonalNumberComponent.toDict (Runtime class dictionary)
- items.customizations.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.customizations.ApplyArea - **DECLARES_METHOD** -> items.customizations.ApplyArea.getAppliedCount (Runtime class dictionary)
- items.customizations.EmptyComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations - **IMPORTS** -> copy (Runtime module namespace reference)
- items.customizations.PaintComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.PaintComponent - **DECLARES_METHOD** -> items.customizations.PaintComponent.toDict (Runtime class dictionary)
- items.customizations.SerializationException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- items.customizations.CamouflageComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.CamouflageComponent - **DECLARES_METHOD** -> items.customizations.CamouflageComponent.toDict (Runtime class dictionary)
- items.customizations.StatTrackerComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- items.customizations.FieldType - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.customizations.FieldType - **DECLARES_METHOD** -> items.customizations.FieldType._replace (Runtime class dictionary)
- items.customizations.FieldType - **DECLARES_PROPERTY** -> items.customizations.FieldType.default (Runtime property descriptor)
- items.customizations.FieldType - **DECLARES_METHOD** -> items.customizations.FieldType._make (Runtime class dictionary)
- items.customizations.FieldType - **DECLARES_METHOD** -> items.customizations.FieldType._asdict (Runtime class dictionary)
- items.customizations.FieldType - **DECLARES_PROPERTY** -> items.customizations.FieldType.flags (Runtime property descriptor)
- items.customizations.FieldType - **DECLARES_PROPERTY** -> items.customizations.FieldType.type (Runtime property descriptor)
- items.customizations.ComponentBinDeserializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.customizations.ComponentBinDeserializer - **DECLARES_METHOD** -> items.customizations.ComponentBinDeserializer.decode (Runtime class dictionary)
- items.customizations.ComponentBinDeserializer - **DECLARES_METHOD** -> items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType (Runtime class dictionary)
- items.customizations.ComponentBinDeserializer - **DECLARES_METHOD** -> items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeString (Runtime class dictionary)
- items.customizations.ComponentBinDeserializer - **DECLARES_METHOD** -> items.customizations.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray (Runtime class dictionary)
- items.customizations.ComponentBinDeserializer - **DECLARES_METHOD** -> items.customizations.ComponentBinDeserializer.hasItem (Runtime class dictionary)