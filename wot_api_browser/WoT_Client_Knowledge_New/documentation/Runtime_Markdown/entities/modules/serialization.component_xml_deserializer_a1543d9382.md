# serialization.component_xml_deserializer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/serialization.component_xml_deserializer
- **Objects:** 27
- **Updated:** 2026-12-02 11:22:42

## Objects

### serialization.component_xml_deserializer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serialization/component_xml_deserializer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "Any", 
    "ApplyArea", 
    "ComponentXmlDeserializer", 
    "FieldFlags", 
    "FieldTypes", 
    "IS_EDITOR", 
    "Options", 
    "ResMgr", 
    "SerializableComponent", 
    "SerializationException", 
    "Tuple", 
    "absolute_import", 
    "decodeEnum", 
    "getEditorOnlySection", 
    "iteritems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.ApplyArea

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

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.ApplyArea"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.ComponentXmlDeserializer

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

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, ctx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.ComponentXmlDeserializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, customType, ctx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.ComponentXmlDeserializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, enum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.ComponentXmlDeserializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.ComponentXmlDeserializer.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.ComponentXmlDeserializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.FieldFlags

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

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.FieldFlags._member_type_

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
  "owner_class": "serialization.component_xml_deserializer.FieldFlags"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### serialization.component_xml_deserializer.FieldTypes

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

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.Options

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COMBO_MIRRORED", 
    "MIRRORED_HORIZONTALLY", 
    "MIRRORED_VERTICALLY", 
    "NONE", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS_VALUE", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.SerializableComponent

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

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.SerializationException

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### serialization.component_xml_deserializer.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_xml_deserializer.Tuple"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.decodeEnum

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, enum)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_xml_deserializer.getEditorOnlySection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### serialization.component_xml_deserializer.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- serialization.component_xml_deserializer.FieldTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.component_xml_deserializer.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- serialization.component_xml_deserializer.Tuple - **DECLARES_METHOD** -> serialization.component_xml_deserializer.Tuple._gorg (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializationException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- serialization.component_xml_deserializer - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- serialization.component_xml_deserializer.ComponentXmlDeserializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.component_xml_deserializer.ComponentXmlDeserializer - **DECLARES_METHOD** -> serialization.component_xml_deserializer.ComponentXmlDeserializer.decode (Runtime class dictionary)
- serialization.component_xml_deserializer.ComponentXmlDeserializer - **DECLARES_METHOD** -> serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType (Runtime class dictionary)
- serialization.component_xml_deserializer.ComponentXmlDeserializer - **DECLARES_METHOD** -> serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum (Runtime class dictionary)
- serialization.component_xml_deserializer.ComponentXmlDeserializer - **DECLARES_METHOD** -> serialization.component_xml_deserializer.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray (Runtime class dictionary)
- serialization.component_xml_deserializer.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.component_xml_deserializer.ApplyArea - **DECLARES_METHOD** -> serialization.component_xml_deserializer.ApplyArea.getAppliedCount (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.component_xml_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_xml_deserializer.SerializableComponent.weak_eq (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_xml_deserializer.SerializableComponent.to_dict (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_xml_deserializer.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_xml_deserializer.SerializableComponent.isFilled (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_xml_deserializer.SerializableComponent.copy (Runtime class dictionary)
- serialization.component_xml_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_xml_deserializer.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serialization.component_xml_deserializer.FieldFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- serialization.component_xml_deserializer.FieldFlags - **DECLARES_METHOD** -> serialization.component_xml_deserializer.FieldFlags._member_type_ (Runtime class dictionary)