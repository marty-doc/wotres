# serializable_types.customizations.projection_decal

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/serializable_types.customizations.projection_decal
- **Objects:** 47
- **Updated:** 2026-12-02 11:22:42

## Objects

### serializable_types.customizations.projection_decal

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serializable_types/customizations/projection_decal.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ApplyArea", 
    "C11nSerializationTypes", 
    "DEFAULT_DECAL_TINT_COLOR", 
    "DEFAULT_POSITION", 
    "DEFAULT_ROTATION", 
    "DEFAULT_SCALE", 
    "DEFAULT_SCALE_FACTOR_ID", 
    "FieldFlags", 
    "IS_EDITOR", 
    "Options", 
    "OrderedDict", 
    "ProjectionDecalComponent", 
    "ProjectionDecalMatchingTags", 
    "ReflectionMetaclass", 
    "SerializableComponent", 
    "absolute_import", 
    "intArrayField", 
    "intField", 
    "optionsEnumField", 
    "with_metaclass", 
    "xmlOnlyApplyAreaEnumField", 
    "xmlOnlyFloatArrayField", 
    "xmlOnlyIntField", 
    "xmlOnlyTagsField"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.ApplyArea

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

### serializable_types.customizations.projection_decal.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.ApplyArea"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.C11nSerializationTypes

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.DEFAULT_SCALE_FACTOR_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.FieldFlags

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

### serializable_types.customizations.projection_decal.FieldFlags._member_type_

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
  "owner_class": "serializable_types.customizations.projection_decal.FieldFlags"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### serializable_types.customizations.projection_decal.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.Options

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.ProjectionDecalComponent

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

### serializable_types.customizations.projection_decal.ProjectionDecalComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.projection_decal.ProjectionDecalComponent.isMirroredHorizontally

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.projection_decal.ProjectionDecalComponent.isMirroredVertically

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.ProjectionDecalComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### serializable_types.customizations.projection_decal.ProjectionDecalComponent.matchingTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.projection_decal.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.projection_decal.ProjectionDecalMatchingTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "COVER", 
    "MIMIC", 
    "SAFE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.ReflectionMetaclass

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

type(object) -> the object's type
type(name, bases, dict) -> a new type

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Python API and Object Model

### serializable_types.customizations.projection_decal.ReflectionMetaclass.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.ReflectionMetaclass"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Python API and Object Model

### serializable_types.customizations.projection_decal.SerializableComponent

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

### serializable_types.customizations.projection_decal.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.projection_decal.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.projection_decal.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.projection_decal.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.projection_decal.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.projection_decal.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.projection_decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.projection_decal.intArrayField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=, flags=FieldFlags.NONE)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.intField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0, nonXml=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.optionsEnumField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Python API and Object Model

### serializable_types.customizations.projection_decal.xmlOnlyApplyAreaEnumField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0, flags=FieldFlags.NONE)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.xmlOnlyFloatArrayField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.xmlOnlyIntField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.projection_decal.xmlOnlyTagsField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- serializable_types.customizations.projection_decal.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.projection_decal.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.keys (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.iteritems (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.update (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.pop (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.move_to_end (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.popitem (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.copy (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.iterkeys (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.fromkeys (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.setdefault (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.items (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.clear (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.values (Runtime class dictionary)
- serializable_types.customizations.projection_decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.OrderedDict.itervalues (Runtime class dictionary)
- serializable_types.customizations.projection_decal.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.projection_decal.ApplyArea - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.ApplyArea.getAppliedCount (Runtime class dictionary)
- serializable_types.customizations.projection_decal.FieldFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- serializable_types.customizations.projection_decal.FieldFlags - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.FieldFlags._member_type_ (Runtime class dictionary)
- serializable_types.customizations.projection_decal.ProjectionDecalMatchingTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.projection_decal.ReflectionMetaclass - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.projection_decal.ReflectionMetaclass - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.ReflectionMetaclass.mro (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.projection_decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.SerializableComponent.weak_eq (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.SerializableComponent.to_dict (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.SerializableComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.SerializableComponent.copy (Runtime class dictionary)
- serializable_types.customizations.projection_decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serializable_types.customizations.projection_decal.C11nSerializationTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.projection_decal.ProjectionDecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.projection_decal.ProjectionDecalComponent - **DECLARES_PROPERTY** -> serializable_types.customizations.projection_decal.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- serializable_types.customizations.projection_decal.ProjectionDecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.projection_decal.ProjectionDecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- serializable_types.customizations.projection_decal.ProjectionDecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.projection_decal.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)