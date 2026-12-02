# items.writers.c11n_writers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.writers.c11n_writers
- **Objects:** 155
- **Updated:** 2026-12-02 11:20:21

## Objects

### items.writers.c11n_writers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/writers/c11n_writers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 109, 
  "attribute_names": [
    "ALTERNATE_TO_NAME", 
    "ApplyArea", 
    "AttachmentXmlWriter", 
    "BaseCustomizationItemXmlWriter", 
    "BoolFilterConvertor", 
    "CUSTOMIZATION_ITEMS_NAME_TO_TYPE", 
    "CUSTOMIZATION_ITEMS_TYPE_TO_NAME", 
    "CamouflageTilingType", 
    "CamouflageXmlWriter", 
    "ComponentXmlSerializer", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DECAL_TYPE_STRING", 
    "DEFAULT_GLOSS", 
    "DEFAULT_METALLIC", 
    "DEFAULT_POSITION", 
    "DEFAULT_ROTATION", 
    "DEFAULT_SCALE", 
    "DEFAULT_SCALE_FACTOR_ID", 
    "DecalType", 
    "DecalXmlWriter", 
    "Description", 
    "EMPTY_ITEM_ID", 
    "FILTER_ID_NAME", 
    "FieldFlags", 
    "FieldType", 
    "FieldTypes", 
    "FontXmlWriter", 
    "GroupSectionPicker", 
    "IS_EDITOR", 
    "ITEMS_FILTER_VALUE_DESCRIPTION", 
    "InsigniaXmlWriter", 
    "IntegerFilterConvertor", 
    "ItemsFilterDecalTypeConvertor", 
    "Math", 
    "ModificationXmlWriter", 
    "NAMES", 
    "PaintXmlWriter", 
    "PersonalNumberXmlWriter", 
    "ProjectionDecalType", 
    "ProjectionDecalXmlWriter", 
    "RENT_DEFAULT_BATTLES", 
    "ResMgr", 
    "SeasonType", 
    "SequenceXmlWriter", 
    "SerializableComponent", 
    "SerializationException", 
    "SoftException", 
    "StatTrackerXmlWriter", 
    "StringFilterConvertor", 
    "StyleItem", 
    "StyleXmlWriter", 
    "VEHICLE_FILTER_VALUE_DESCRIPTION", 
    "VehicleFilterLevelConvertor", 
    "VehicleFilterNationConvertor", 
    "VehicleFilterTagsConvertor", 
    "VehicleFilterVehicleConvertor", 
    "_C11nSerializationTypes", 
    "_natkey", 
    "_needWrite", 
    "_rewriteFn", 
    "_xml", 
    "absolute_import", 
    "correctTankNameByCurrentSectionName", 
    "encodeEnum", 
    "encodeFlagEnum", 
    "equalComparator", 
    "findOrCreate", 
    "getDefaultGlossTexture", 
    "isPropertyShared", 
    "iteritems", 
    "itervalues", 
    "iv", 
    "lmap", 
    "namedtuple", 
    "natsorted", 
    "parseIntCompactDescr", 
    "re", 
    "resizeSection", 
    "rewriteBool", 
    "rewriteCamouflageGlossMetallicSettings", 
    "rewriteCamouflageNormalSettings", 
    "rewriteCamouflageRotation", 
    "rewriteCamouflageScales", 
    "rewriteCamouflageTiling", 
    "rewriteCamouflageTilingSettings", 
    "rewriteEffects", 
    "rewriteEmissionParams", 
    "rewriteFloat", 
    "rewriteInt", 
    "rewritePalettes", 
    "rewriteString", 
    "rewriteTags", 
    "rewriteVector2", 
    "rewriteVector3", 
    "rewriteVector4", 
    "saveCustomizationItems", 
    "saveItemFilter", 
    "typing", 
    "writeFontAlphabet", 
    "writeFontType", 
    "writeGroup", 
    "writeItemType"
  ]
}

### items.writers.c11n_writers.ApplyArea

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

### items.writers.c11n_writers.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.ApplyArea"
}

### items.writers.c11n_writers.AttachmentXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.AttachmentXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.AttachmentXmlWriter"
}

### items.writers.c11n_writers.BaseCustomizationItemXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "writeBase", 
    "writeBaseGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.writers.c11n_writers.BaseCustomizationItemXmlWriter.writeBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.writers.c11n_writers.BaseCustomizationItemXmlWriter.writeBaseGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.writers.c11n_writers.BoolFilterConvertor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.BoolFilterConvertor.convertToString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valuesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.BoolFilterConvertor"
}

### items.writers.c11n_writers.CamouflageTilingType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ABSOLUTE", 
    "LEGACY", 
    "NONE", 
    "RANGE", 
    "RELATIVE", 
    "RELATIVEWITHFACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.writers.c11n_writers.CamouflageXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.writers.c11n_writers.CamouflageXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.CamouflageXmlWriter"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.writers.c11n_writers.ComponentXmlSerializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ComponentXmlSerializer__encodeArray", 
    "_ComponentXmlSerializer__encodeCustomType", 
    "_ComponentXmlSerializer__encodeValue", 
    "encode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeArray

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.ComponentXmlSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeCustomType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.ComponentXmlSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.ComponentXmlSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.ComponentXmlSerializer.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.ComponentXmlSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.CustomizationType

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

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.writers.c11n_writers.DEFAULT_GLOSS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.509

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### items.writers.c11n_writers.DEFAULT_METALLIC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.23

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### items.writers.c11n_writers.DEFAULT_SCALE_FACTOR_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### items.writers.c11n_writers.DecalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EMBLEM", 
    "INSCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.DecalXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.DecalXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.DecalXmlWriter"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.Description

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FiltedFiels(section, attributeName, convertor, defaultValue)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attributeName", 
    "convertor", 
    "defaultValue", 
    "section"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### items.writers.c11n_writers.Description._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.Description"
}

### items.writers.c11n_writers.Description._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FiltedFiels object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.Description"
}

### items.writers.c11n_writers.Description._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FiltedFiels object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.Description"
}

### items.writers.c11n_writers.Description.attributeName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.Description"
}

**Additional Topics:** XML and Game Configuration

### items.writers.c11n_writers.Description.convertor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.Description"
}

### items.writers.c11n_writers.Description.defaultValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.Description"
}

### items.writers.c11n_writers.Description.section

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.Description"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items.writers.c11n_writers.EMPTY_ITEM_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22222

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### items.writers.c11n_writers.FieldFlags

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

### items.writers.c11n_writers.FieldFlags._member_type_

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
  "owner_class": "items.writers.c11n_writers.FieldFlags"
}

**Additional Topics:** Localization and Text

### items.writers.c11n_writers.FieldType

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

### items.writers.c11n_writers.FieldType._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.FieldType"
}

### items.writers.c11n_writers.FieldType._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FieldType object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.FieldType"
}

### items.writers.c11n_writers.FieldType._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FieldType object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.FieldType"
}

### items.writers.c11n_writers.FieldType.default

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.FieldType"
}

### items.writers.c11n_writers.FieldType.flags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.FieldType"
}

### items.writers.c11n_writers.FieldType.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.FieldType"
}

### items.writers.c11n_writers.FieldTypes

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

### items.writers.c11n_writers.FontXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### items.writers.c11n_writers.FontXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.FontXmlWriter"
}

**Additional Topics:** Localization and Text

### items.writers.c11n_writers.GroupSectionPicker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items.writers.c11n_writers.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.writers.c11n_writers.InsigniaXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.InsigniaXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.InsigniaXmlWriter"
}

### items.writers.c11n_writers.IntegerFilterConvertor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.IntegerFilterConvertor.convertToString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valuesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.IntegerFilterConvertor"
}

### items.writers.c11n_writers.ItemsFilterDecalTypeConvertor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.ItemsFilterDecalTypeConvertor.convertToString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valuesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.ItemsFilterDecalTypeConvertor"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.ModificationXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.ModificationXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.ModificationXmlWriter"
}

### items.writers.c11n_writers.PaintXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.PaintXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.PaintXmlWriter"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.PersonalNumberXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.PersonalNumberXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.PersonalNumberXmlWriter"
}

### items.writers.c11n_writers.ProjectionDecalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "POSITION", 
    "TAGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.ProjectionDecalXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.ProjectionDecalXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.ProjectionDecalXmlWriter"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.RENT_DEFAULT_BATTLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic

### items.writers.c11n_writers.SeasonType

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

### items.writers.c11n_writers.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.SeasonType"
}

**Additional Topics:** Battle Logic

### items.writers.c11n_writers.SequenceXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

### items.writers.c11n_writers.SequenceXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.SequenceXmlWriter"
}

### items.writers.c11n_writers.SerializableComponent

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

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### items.writers.c11n_writers.SerializationException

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

**Additional Topics:** Logging and Diagnostics

### items.writers.c11n_writers.SoftException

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

### items.writers.c11n_writers.StatTrackerXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.c11n_writers.StatTrackerXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StatTrackerXmlWriter"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.c11n_writers.StringFilterConvertor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers.StringFilterConvertor.convertToString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valuesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StringFilterConvertor"
}

### items.writers.c11n_writers.StyleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_changeableSlotTypes", 
    "_iteratePartsOutfit", 
    "_opPartsOutfit", 
    "addPartsToOutfit", 
    "allSlots", 
    "alternateItems", 
    "changePartsOutfitExceptGunInsignia", 
    "changeableSlotTypes", 
    "clearableSlotTypes", 
    "dependencies", 
    "dependenciesAncestors", 
    "hasContaineOutfitPart", 
    "hasDependent", 
    "is3D", 
    "isEditable", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionRewindEnabled", 
    "isRent", 
    "isVictim", 
    "isWithSerialNumber", 
    "itemType", 
    "itemsFilters", 
    "modelsSet", 
    "nonTankMaterials", 
    "outfits", 
    "questsProgression", 
    "removePartrsFromOutfit", 
    "rentCount", 
    "styleProgressions"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem._iteratePartsOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, intCDs, removeFromOutfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem._opPartsOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem.addPartsToOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem.changePartsOutfitExceptGunInsignia

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfitComponent, *intCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem.changeableSlotTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem.clearableSlotTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem.hasContaineOutfitPart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem.hasDependent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem.is3D

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem.isItemInstallable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem.isLockedOnVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization, Vehicles

### items.writers.c11n_writers.StyleItem.isProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization, Progression and Economy

### items.writers.c11n_writers.StyleItem.isProgressionRewindEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization, Progression and Economy

### items.writers.c11n_writers.StyleItem.isVictim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem.isWithSerialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleItem.removePartrsFromOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleItem"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleXmlWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StyleXmlWriter__outfitSerializer", 
    "_StyleXmlWriter__write3dProgression", 
    "_StyleXmlWriter__writeAlternateItems", 
    "_StyleXmlWriter__writeDependencies", 
    "_StyleXmlWriter__writeFiltersItems", 
    "_StyleXmlWriter__writeOutfit", 
    "_StyleXmlWriter__writeOutfits", 
    "write"
  ], 
  "bases": [
    "items.writers.c11n_writers.BaseCustomizationItemXmlWriter"
  ]
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__write3dProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression, isection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter"
}

**Additional Topics:** Vehicle Customization, Progression and Economy

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeAlternateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alterItems, isection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dependencies, isection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeFiltersItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters, isection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oSections, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfits, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.StyleXmlWriter.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.StyleXmlWriter"
}

**Additional Topics:** Vehicle Customization

### items.writers.c11n_writers.VehicleFilterLevelConvertor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.writers.c11n_writers.VehicleFilterLevelConvertor.convertToString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valuesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.VehicleFilterLevelConvertor"
}

**Additional Topics:** Vehicles

### items.writers.c11n_writers.VehicleFilterNationConvertor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.writers.c11n_writers.VehicleFilterNationConvertor.convertToString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valuesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.VehicleFilterNationConvertor"
}

**Additional Topics:** Vehicles

### items.writers.c11n_writers.VehicleFilterTagsConvertor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.writers.c11n_writers.VehicleFilterTagsConvertor.convertToString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valuesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.VehicleFilterTagsConvertor"
}

**Additional Topics:** Vehicles

### items.writers.c11n_writers.VehicleFilterVehicleConvertor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "convertToString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.writers.c11n_writers.VehicleFilterVehicleConvertor.convertToString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valuesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.c11n_writers.VehicleFilterVehicleConvertor"
}

**Additional Topics:** Vehicles

### items.writers.c11n_writers._C11nSerializationTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "DECAL", 
    "DEFAULT", 
    "INSIGNIA", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "SEQUENCE", 
    "STAT_TRACKER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.writers.c11n_writers._natkey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers._needWrite

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, propertyPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers._rewriteFn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.correctTankNameByCurrentSectionName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, tankName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### items.writers.c11n_writers.encodeEnum

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumClass, intValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.encodeFlagEnum

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumClass, intValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.equalComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.findOrCreate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.getDefaultGlossTexture

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Graphics and Rendering

### items.writers.c11n_writers.isPropertyShared

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (instance, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment

### items.writers.c11n_writers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.natsorted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seq)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.resizeSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, newSize, newName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items.writers.c11n_writers.rewriteBool

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.rewriteCamouflageGlossMetallicSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, camouflageItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Resources and Configuration, XML and Game Configuration

### items.writers.c11n_writers.rewriteCamouflageNormalSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, camouflageItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Resources and Configuration, XML and Game Configuration

### items.writers.c11n_writers.rewriteCamouflageRotation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, camouflageItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.writers.c11n_writers.rewriteCamouflageScales

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, camouflageItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.writers.c11n_writers.rewriteCamouflageTiling

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, camouflageItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.writers.c11n_writers.rewriteCamouflageTilingSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, camouflageItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Resources and Configuration, XML and Game Configuration

### items.writers.c11n_writers.rewriteEffects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### items.writers.c11n_writers.rewriteEmissionParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### items.writers.c11n_writers.rewriteFloat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.rewriteInt

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.rewritePalettes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.rewriteString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.rewriteTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.rewriteVector2

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.rewriteVector3

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.rewriteVector4

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.saveCustomizationItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache, folder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.writers.c11n_writers.saveItemFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filter, section, filterName, valueDescription)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.writeFontAlphabet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### items.writers.c11n_writers.writeFontType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (writer, cache, folder, itemName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### items.writers.c11n_writers.writeGroup

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.writers.c11n_writers.writeItemType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- items.writers.c11n_writers.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.ApplyArea - **DECLARES_METHOD** -> items.writers.c11n_writers.ApplyArea.getAppliedCount (Runtime class dictionary)
- items.writers.c11n_writers.VehicleFilterNationConvertor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.VehicleFilterNationConvertor - **DECLARES_METHOD** -> items.writers.c11n_writers.VehicleFilterNationConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.SeasonType - **DECLARES_METHOD** -> items.writers.c11n_writers.SeasonType.fromArenaKind (Runtime class dictionary)
- items.writers.c11n_writers - **IMPORTS** -> Math (Runtime module namespace reference)
- items.writers.c11n_writers.BoolFilterConvertor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.BoolFilterConvertor - **DECLARES_METHOD** -> items.writers.c11n_writers.BoolFilterConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.AttachmentXmlWriter - **INHERITS** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.AttachmentXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.AttachmentXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers._C11nSerializationTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.ProjectionDecalXmlWriter - **INHERITS** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.ProjectionDecalXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.ProjectionDecalXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers - **IMPORTS** -> typing (Runtime module namespace reference)
- items.writers.c11n_writers.StatTrackerXmlWriter - **INHERITS** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.StatTrackerXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.StatTrackerXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.DecalXmlWriter - **INHERITS** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.DecalXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.DecalXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.BaseCustomizationItemXmlWriter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.BaseCustomizationItemXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter.writeBaseGroup (Runtime class dictionary)
- items.writers.c11n_writers.BaseCustomizationItemXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter.writeBase (Runtime class dictionary)
- items.writers.c11n_writers.ComponentXmlSerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.ComponentXmlSerializer - **DECLARES_METHOD** -> items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeValue (Runtime class dictionary)
- items.writers.c11n_writers.ComponentXmlSerializer - **DECLARES_METHOD** -> items.writers.c11n_writers.ComponentXmlSerializer.encode (Runtime class dictionary)
- items.writers.c11n_writers.ComponentXmlSerializer - **DECLARES_METHOD** -> items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeArray (Runtime class dictionary)
- items.writers.c11n_writers.ComponentXmlSerializer - **DECLARES_METHOD** -> items.writers.c11n_writers.ComponentXmlSerializer._ComponentXmlSerializer__encodeCustomType (Runtime class dictionary)
- items.writers.c11n_writers.VehicleFilterVehicleConvertor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.VehicleFilterVehicleConvertor - **DECLARES_METHOD** -> items.writers.c11n_writers.VehicleFilterVehicleConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.StringFilterConvertor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.StringFilterConvertor - **DECLARES_METHOD** -> items.writers.c11n_writers.StringFilterConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.DecalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.SerializationException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- items.writers.c11n_writers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.writers.c11n_writers.SequenceXmlWriter - **INHERITS** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.SequenceXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.SequenceXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.IntegerFilterConvertor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.IntegerFilterConvertor - **DECLARES_METHOD** -> items.writers.c11n_writers.IntegerFilterConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.ItemsFilterDecalTypeConvertor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.ItemsFilterDecalTypeConvertor - **DECLARES_METHOD** -> items.writers.c11n_writers.ItemsFilterDecalTypeConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.FieldTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items.writers.c11n_writers.CamouflageXmlWriter - **INHERITS** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.CamouflageXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.CamouflageXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.SerializableComponent - **DECLARES_METHOD** -> items.writers.c11n_writers.SerializableComponent.weak_eq (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent - **DECLARES_METHOD** -> items.writers.c11n_writers.SerializableComponent.to_dict (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent - **DECLARES_METHOD** -> items.writers.c11n_writers.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent - **DECLARES_METHOD** -> items.writers.c11n_writers.SerializableComponent.isFilled (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent - **DECLARES_METHOD** -> items.writers.c11n_writers.SerializableComponent.copy (Runtime class dictionary)
- items.writers.c11n_writers.SerializableComponent - **DECLARES_METHOD** -> items.writers.c11n_writers.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- items.writers.c11n_writers.Description - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.writers.c11n_writers.Description - **DECLARES_METHOD** -> items.writers.c11n_writers.Description._make (Runtime class dictionary)
- items.writers.c11n_writers.Description - **DECLARES_PROPERTY** -> items.writers.c11n_writers.Description.attributeName (Runtime property descriptor)
- items.writers.c11n_writers.Description - **DECLARES_METHOD** -> items.writers.c11n_writers.Description._replace (Runtime class dictionary)
- items.writers.c11n_writers.Description - **DECLARES_METHOD** -> items.writers.c11n_writers.Description._asdict (Runtime class dictionary)
- items.writers.c11n_writers.Description - **DECLARES_PROPERTY** -> items.writers.c11n_writers.Description.convertor (Runtime property descriptor)
- items.writers.c11n_writers.Description - **DECLARES_PROPERTY** -> items.writers.c11n_writers.Description.section (Runtime property descriptor)
- items.writers.c11n_writers.Description - **DECLARES_PROPERTY** -> items.writers.c11n_writers.Description.defaultValue (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem - **INHERITS** -> items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.writers.c11n_writers.StyleItem - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleItem.isVictim (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem - **DECLARES_PROPERTY** -> items.writers.c11n_writers.StyleItem.is3D (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleItem.changePartsOutfitExceptGunInsignia (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem - **DECLARES_PROPERTY** -> items.writers.c11n_writers.StyleItem.isLockedOnVehicle (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem - **DECLARES_PROPERTY** -> items.writers.c11n_writers.StyleItem.changeableSlotTypes (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem - **DECLARES_PROPERTY** -> items.writers.c11n_writers.StyleItem.isWithSerialNumber (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleItem.isItemInstallable (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleItem.addPartsToOutfit (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem - **DECLARES_PROPERTY** -> items.writers.c11n_writers.StyleItem.clearableSlotTypes (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem - **DECLARES_PROPERTY** -> items.writers.c11n_writers.StyleItem.hasDependent (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem - **DECLARES_PROPERTY** -> items.writers.c11n_writers.StyleItem.isProgression (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem - **DECLARES_PROPERTY** -> items.writers.c11n_writers.StyleItem.hasContaineOutfitPart (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleItem.removePartrsFromOutfit (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem - **DECLARES_PROPERTY** -> items.writers.c11n_writers.StyleItem.isProgressionRewindEnabled (Runtime property descriptor)
- items.writers.c11n_writers.StyleItem - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleItem._opPartsOutfit (Runtime class dictionary)
- items.writers.c11n_writers.StyleItem - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleItem._iteratePartsOutfit (Runtime class dictionary)
- items.writers.c11n_writers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.writers.c11n_writers - **IMPORTS** -> re (Runtime module namespace reference)
- items.writers.c11n_writers.CamouflageTilingType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.ModificationXmlWriter - **INHERITS** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.ModificationXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.ModificationXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.GroupSectionPicker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.VehicleFilterLevelConvertor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.VehicleFilterLevelConvertor - **DECLARES_METHOD** -> items.writers.c11n_writers.VehicleFilterLevelConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.FieldFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- items.writers.c11n_writers.FieldFlags - **DECLARES_METHOD** -> items.writers.c11n_writers.FieldFlags._member_type_ (Runtime class dictionary)
- items.writers.c11n_writers.InsigniaXmlWriter - **INHERITS** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.InsigniaXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.InsigniaXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.PaintXmlWriter - **INHERITS** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.PaintXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.PaintXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.writers.c11n_writers.VehicleFilterTagsConvertor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.VehicleFilterTagsConvertor - **DECLARES_METHOD** -> items.writers.c11n_writers.VehicleFilterTagsConvertor.convertToString (Runtime class dictionary)
- items.writers.c11n_writers.PersonalNumberXmlWriter - **INHERITS** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.PersonalNumberXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.PersonalNumberXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.ProjectionDecalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.FieldType - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.writers.c11n_writers.FieldType - **DECLARES_METHOD** -> items.writers.c11n_writers.FieldType._replace (Runtime class dictionary)
- items.writers.c11n_writers.FieldType - **DECLARES_PROPERTY** -> items.writers.c11n_writers.FieldType.default (Runtime property descriptor)
- items.writers.c11n_writers.FieldType - **DECLARES_METHOD** -> items.writers.c11n_writers.FieldType._make (Runtime class dictionary)
- items.writers.c11n_writers.FieldType - **DECLARES_METHOD** -> items.writers.c11n_writers.FieldType._asdict (Runtime class dictionary)
- items.writers.c11n_writers.FieldType - **DECLARES_PROPERTY** -> items.writers.c11n_writers.FieldType.flags (Runtime property descriptor)
- items.writers.c11n_writers.FieldType - **DECLARES_PROPERTY** -> items.writers.c11n_writers.FieldType.type (Runtime property descriptor)
- items.writers.c11n_writers.FontXmlWriter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.writers.c11n_writers.FontXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.FontXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter - **INHERITS** -> items.writers.c11n_writers.BaseCustomizationItemXmlWriter (Runtime class __bases__)
- items.writers.c11n_writers.StyleXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeOutfits (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeAlternateItems (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeOutfit (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__write3dProgression (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleXmlWriter.write (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeDependencies (Runtime class dictionary)
- items.writers.c11n_writers.StyleXmlWriter - **DECLARES_METHOD** -> items.writers.c11n_writers.StyleXmlWriter._StyleXmlWriter__writeFiltersItems (Runtime class dictionary)