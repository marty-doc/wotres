# serializable_types.customizations.customization_outfit

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/serializable_types.customizations.customization_outfit
- **Objects:** 105
- **Updated:** 2026-12-02 11:22:41

## Objects

### serializable_types.customizations.customization_outfit

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serializable_types/customizations/customization_outfit.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ApplyArea", 
    "AttachmentComponent", 
    "C11nSerializationTypes", 
    "CamouflageComponent", 
    "ComponentBinSerializer", 
    "CustomizationOutfit", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DecalComponent", 
    "EMPTY_ITEM_ID", 
    "HIDDEN_CAMOUFLAGE_ID", 
    "InsigniaComponent", 
    "LOG_ERROR", 
    "NamedVector", 
    "OrderedDict", 
    "OrderedSet", 
    "PaintComponent", 
    "PersonalNumberComponent", 
    "ProjectionDecalComponent", 
    "ReflectionMetaclass", 
    "SequenceComponent", 
    "SerializableComponent", 
    "SoftException", 
    "StatTrackerComponent", 
    "TYPE_CHECKING", 
    "_setComponentsRegion", 
    "absolute_import", 
    "cn", 
    "customArrayField", 
    "defaultdict", 
    "getAllItemsFromOutfit", 
    "getDifferVehiclePartNames", 
    "intArrayField", 
    "intField", 
    "listitems", 
    "reduce", 
    "strField", 
    "viewitems", 
    "with_metaclass"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.ApplyArea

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

### serializable_types.customizations.customization_outfit.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.ApplyArea"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.AttachmentComponent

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

### serializable_types.customizations.customization_outfit.AttachmentComponent.isRotated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.customization_outfit.AttachmentComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.AttachmentComponent.setScaleFactorId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemScaleFactorId, slotScaleFactorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.AttachmentComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.C11nSerializationTypes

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

### serializable_types.customizations.customization_outfit.CamouflageComponent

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

### serializable_types.customizations.customization_outfit.CamouflageComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CamouflageComponent"
}

### serializable_types.customizations.customization_outfit.ComponentBinSerializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ComponentBinSerializer__serialize", 
    "_ComponentBinSerializer__serializeArray", 
    "_ComponentBinSerializer__serializeCustomType", 
    "_ComponentBinSerializer__serializeString", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.ComponentBinSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit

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

### serializable_types.customizations.customization_outfit.CustomizationOutfit.applyAreaBitmaskToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.applyDiff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.countComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.dismountComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.dismountUnsuitableComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, oldVehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.empty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.getDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.getGunInsignias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.getInvisibilityCamouflageId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Detection and Visibility

### serializable_types.customizations.customization_outfit.CustomizationOutfit.makeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.removeComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.shrinkAreaBitmask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.slotIdToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationOutfit.wipe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.CustomizationType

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

### serializable_types.customizations.customization_outfit.DecalComponent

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

### serializable_types.customizations.customization_outfit.DecalComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.DecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.EMPTY_ITEM_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22222

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.HIDDEN_CAMOUFLAGE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### serializable_types.customizations.customization_outfit.InsigniaComponent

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

### serializable_types.customizations.customization_outfit.InsigniaComponent.isGunInsignia

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.InsigniaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.NamedVector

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

### serializable_types.customizations.customization_outfit.OrderedDict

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

### serializable_types.customizations.customization_outfit.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "add", 
    "clear", 
    "difference", 
    "difference_update", 
    "discard", 
    "insert", 
    "intersection", 
    "intersection_update", 
    "remove", 
    "symmetric_difference", 
    "symmetric_difference_update", 
    "union", 
    "update"
  ], 
  "bases": [
    "__builtin__.set"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet.difference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet.difference_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet.insert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet.intersection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### serializable_types.customizations.customization_outfit.OrderedSet.intersection_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### serializable_types.customizations.customization_outfit.OrderedSet.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet.symmetric_difference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet.symmetric_difference_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet.union

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.OrderedSet.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.OrderedSet"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.PaintComponent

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

### serializable_types.customizations.customization_outfit.PaintComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.PaintComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.PersonalNumberComponent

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

### serializable_types.customizations.customization_outfit.PersonalNumberComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.PersonalNumberComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.PersonalNumberComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.PersonalNumberComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.ProjectionDecalComponent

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

### serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isMirroredHorizontally

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isMirroredVertically

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.ProjectionDecalComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### serializable_types.customizations.customization_outfit.ProjectionDecalComponent.matchingTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.customization_outfit.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.ReflectionMetaclass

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

### serializable_types.customizations.customization_outfit.ReflectionMetaclass.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.ReflectionMetaclass"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Python API and Object Model

### serializable_types.customizations.customization_outfit.SequenceComponent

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

### serializable_types.customizations.customization_outfit.SerializableComponent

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

### serializable_types.customizations.customization_outfit.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.SerializableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.SoftException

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

### serializable_types.customizations.customization_outfit.StatTrackerComponent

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

### serializable_types.customizations.customization_outfit.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit._setComponentsRegion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component, region)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.customArrayField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.customization_outfit.defaultdict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.getAllItemsFromOutfit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.getDifferVehiclePartNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (newVehDescr, oldVehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### serializable_types.customizations.customization_outfit.intArrayField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=, flags=FieldFlags.NONE)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.intField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0, nonXml=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.reduce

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.strField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.customization_outfit.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.customization_outfit.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Python API and Object Model

## Relationships

- serializable_types.customizations.customization_outfit.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.defaultdict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.defaultdict.copy (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.keys (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.iteritems (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.update (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.pop (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.move_to_end (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.popitem (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.copy (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.iterkeys (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.fromkeys (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.setdefault (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.items (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.clear (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.values (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedDict - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedDict.itervalues (Runtime class dictionary)
- serializable_types.customizations.customization_outfit - **IMPORTS** -> items.components.c11n_components (Runtime module namespace reference)
- serializable_types.customizations.customization_outfit.PaintComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.PaintComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.PaintComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ReflectionMetaclass - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.ReflectionMetaclass - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.ReflectionMetaclass.mro (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.InsigniaComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.InsigniaComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.InsigniaComponent.isGunInsignia (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.NamedVector - **INHERITS** -> collections.defaultdict (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.OrderedSet - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.difference_update (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.symmetric_difference_update (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.symmetric_difference (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.update (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.remove (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.difference (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.insert (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.intersection (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.union (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.clear (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.intersection_update (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.add (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.OrderedSet - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.OrderedSet.discard (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.C11nSerializationTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.ComponentBinSerializer.serialize (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ComponentBinSerializer - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.StatTrackerComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.ProjectionDecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.ProjectionDecalComponent - **DECLARES_PROPERTY** -> serializable_types.customizations.customization_outfit.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- serializable_types.customizations.customization_outfit.ProjectionDecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ProjectionDecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.ProjectionDecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CamouflageComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.CamouflageComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CamouflageComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.AttachmentComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.AttachmentComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.AttachmentComponent.setScaleFactorId (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.AttachmentComponent - **DECLARES_PROPERTY** -> serializable_types.customizations.customization_outfit.AttachmentComponent.isRotated (Runtime property descriptor)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.removeComponents (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.countComponents (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.removeComponent (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.wipe (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.applyDiff (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_PROPERTY** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.empty (Runtime property descriptor)
- serializable_types.customizations.customization_outfit.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.CustomizationOutfit.getDiff (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.PersonalNumberComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.PersonalNumberComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.PersonalNumberComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.PersonalNumberComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.PersonalNumberComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SequenceComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.ApplyArea - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.ApplyArea.getAppliedCount (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.SerializableComponent.weak_eq (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.SerializableComponent.to_dict (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.SerializableComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.SerializableComponent.copy (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.SerializableComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serializable_types.customizations.customization_outfit.DecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.customization_outfit.DecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.customization_outfit.DecalComponent.toDict (Runtime class dictionary)