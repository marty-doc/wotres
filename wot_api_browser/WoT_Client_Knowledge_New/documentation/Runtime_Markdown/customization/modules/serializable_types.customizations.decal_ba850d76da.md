# serializable_types.customizations.decal

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/serializable_types.customizations.decal
- **Objects:** 35
- **Updated:** 2026-12-02 11:22:41

## Objects

### serializable_types.customizations.decal

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serializable_types/customizations/decal.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ApplyArea", 
    "C11nSerializationTypes", 
    "DecalComponent", 
    "Dict", 
    "OrderedDict", 
    "ReflectionMetaclass", 
    "SerializableComponent", 
    "absolute_import", 
    "applyAreaEnumField", 
    "intField", 
    "with_metaclass"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.ApplyArea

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

### serializable_types.customizations.decal.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.ApplyArea"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.C11nSerializationTypes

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

### serializable_types.customizations.decal.DecalComponent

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

### serializable_types.customizations.decal.DecalComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.DecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.decal.Dict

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

### serializable_types.customizations.decal.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.Dict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict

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

### serializable_types.customizations.decal.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.ReflectionMetaclass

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

### serializable_types.customizations.decal.ReflectionMetaclass.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.ReflectionMetaclass"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Python API and Object Model

### serializable_types.customizations.decal.SerializableComponent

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

### serializable_types.customizations.decal.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.decal.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.decal.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.decal.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.decal.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.decal.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.decal.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.decal.applyAreaEnumField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.intField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0, nonXml=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.decal.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Python API and Object Model

## Relationships

- serializable_types.customizations.decal.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.decal.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.keys (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.iteritems (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.update (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.pop (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.move_to_end (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.popitem (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.copy (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.iterkeys (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.fromkeys (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.setdefault (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.items (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.clear (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.values (Runtime class dictionary)
- serializable_types.customizations.decal.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.decal.OrderedDict.itervalues (Runtime class dictionary)
- serializable_types.customizations.decal.C11nSerializationTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.decal.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.decal.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.decal.Dict - **DECLARES_METHOD** -> serializable_types.customizations.decal.Dict._gorg (Runtime class dictionary)
- serializable_types.customizations.decal.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.decal.ApplyArea - **DECLARES_METHOD** -> serializable_types.customizations.decal.ApplyArea.getAppliedCount (Runtime class dictionary)
- serializable_types.customizations.decal.ReflectionMetaclass - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.decal.ReflectionMetaclass - **DECLARES_METHOD** -> serializable_types.customizations.decal.ReflectionMetaclass.mro (Runtime class dictionary)
- serializable_types.customizations.decal.DecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.decal.DecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.decal.DecalComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.decal.SerializableComponent.weak_eq (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.decal.SerializableComponent.to_dict (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.decal.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.decal.SerializableComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.decal.SerializableComponent.copy (Runtime class dictionary)
- serializable_types.customizations.decal.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.decal.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)