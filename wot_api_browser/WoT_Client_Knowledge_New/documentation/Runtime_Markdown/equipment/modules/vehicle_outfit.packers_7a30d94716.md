# vehicle_outfit.packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicle_outfit.packers
- **Objects:** 95
- **Updated:** 2026-12-02 11:23:19

## Objects

### vehicle_outfit.packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/vehicle_outfit/packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "AttachmentComponent", 
    "AttachmentPacker", 
    "CamouflageComponent", 
    "CamouflagePacker", 
    "CustomizationPacker", 
    "CustomizationType", 
    "DecalComponent", 
    "DecalPacker", 
    "GUI_ITEM_TYPE", 
    "IS_EDITOR", 
    "InsigniaComponent", 
    "InsigniaPacker", 
    "LOG_WARNING", 
    "ModificationPacker", 
    "PaintComponent", 
    "PaintPacker", 
    "PersonalNumberComponent", 
    "PersonalNumberPacker", 
    "ProjectionDecalComponent", 
    "ProjectionDecalPacker", 
    "SequenceComponent", 
    "SequencePacker", 
    "SoftException", 
    "StatTrackerComponent", 
    "StatTrackerPacker", 
    "absolute_import", 
    "getItemByCompactDescr", 
    "isComponentComplex", 
    "long", 
    "makeIntCompactDescrByID", 
    "pickPacker", 
    "pickPackers", 
    "product"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.AttachmentComponent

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.AttachmentComponent.isRotated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.packers.AttachmentComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.AttachmentComponent.setScaleFactorId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemScaleFactorId, slotScaleFactorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.AttachmentComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.AttachmentPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.AttachmentPacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.AttachmentPacker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.AttachmentPacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.AttachmentPacker"
}

**Additional Topics:** Security and Validation, Vehicles

### vehicle_outfit.packers.AttachmentPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.AttachmentPacker"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.AttachmentPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.AttachmentPacker"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.CamouflageComponent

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

**Additional Topics:** Vehicle Customization, Detection and Visibility, Entities and Components, User Interface

### vehicle_outfit.packers.CamouflageComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.CamouflageComponent"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Entities and Components, User Interface

### vehicle_outfit.packers.CamouflagePacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Vehicles

### vehicle_outfit.packers.CamouflagePacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.CamouflagePacker"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Entities and Components, User Interface

### vehicle_outfit.packers.CamouflagePacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.CamouflagePacker"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Security and Validation, Vehicles

### vehicle_outfit.packers.CamouflagePacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.CamouflagePacker"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Vehicles

### vehicle_outfit.packers.CamouflagePacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.CamouflagePacker"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Vehicles

### vehicle_outfit.packers.CustomizationPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "create", 
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "removePreview", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.packers.CustomizationPacker.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (component, cType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.packers.CustomizationPacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### vehicle_outfit.packers.CustomizationPacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Security and Validation, Vehicles

### vehicle_outfit.packers.CustomizationPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.packers.CustomizationPacker.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### vehicle_outfit.packers.CustomizationPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.CustomizationPacker"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.packers.CustomizationType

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

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.packers.DecalComponent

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

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.DecalComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.DecalComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.DecalPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_LOCK_SUBCOMP_ID", 
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.packers.DecalPacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.DecalPacker"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.DecalPacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.DecalPacker"
}

**Additional Topics:** Vehicle Customization, Security and Validation, Vehicles

### vehicle_outfit.packers.DecalPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.DecalPacker"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.packers.DecalPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.DecalPacker"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.packers.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.InsigniaComponent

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.InsigniaComponent.isGunInsignia

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.InsigniaComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.InsigniaPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.InsigniaPacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.InsigniaPacker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.InsigniaPacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.InsigniaPacker"
}

**Additional Topics:** Security and Validation, Vehicles

### vehicle_outfit.packers.InsigniaPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.InsigniaPacker"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.InsigniaPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.InsigniaPacker"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicle_outfit.packers.ModificationPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.ModificationPacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ModificationPacker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.ModificationPacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ModificationPacker"
}

**Additional Topics:** Security and Validation, Vehicles

### vehicle_outfit.packers.ModificationPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ModificationPacker"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.ModificationPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ModificationPacker"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.PaintComponent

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

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.PaintComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.PaintComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.PaintPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.packers.PaintPacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.PaintPacker"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.PaintPacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.PaintPacker"
}

**Additional Topics:** Vehicle Customization, Security and Validation, Vehicles

### vehicle_outfit.packers.PaintPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.PaintPacker"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.packers.PaintPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.PaintPacker"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.packers.PersonalNumberComponent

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.PersonalNumberComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.PersonalNumberComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.PersonalNumberComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.PersonalNumberComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.PersonalNumberPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.PersonalNumberPacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.PersonalNumberPacker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.PersonalNumberPacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.PersonalNumberPacker"
}

**Additional Topics:** Security and Validation, Vehicles

### vehicle_outfit.packers.PersonalNumberPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.PersonalNumberPacker"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.PersonalNumberPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.PersonalNumberPacker"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.ProjectionDecalComponent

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

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.ProjectionDecalComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.ProjectionDecalComponent.isMirroredHorizontally

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.ProjectionDecalComponent.isMirroredVertically

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalComponent"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Entities and Components, User Interface

### vehicle_outfit.packers.ProjectionDecalComponent.matchingTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.packers.ProjectionDecalComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.ProjectionDecalPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STYLED_SLOT_ID", 
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "removePreview", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.packers.ProjectionDecalPacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalPacker"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.ProjectionDecalPacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalPacker"
}

**Additional Topics:** Vehicle Customization, Security and Validation, Vehicles

### vehicle_outfit.packers.ProjectionDecalPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalPacker"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.packers.ProjectionDecalPacker.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### vehicle_outfit.packers.ProjectionDecalPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.ProjectionDecalPacker"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.packers.SequenceComponent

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.SequencePacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.SequencePacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.SequencePacker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.SequencePacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.SequencePacker"
}

**Additional Topics:** Security and Validation, Vehicles

### vehicle_outfit.packers.SequencePacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.SequencePacker"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.SequencePacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.SequencePacker"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.SoftException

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicle_outfit.packers.StatTrackerComponent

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

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### vehicle_outfit.packers.StatTrackerPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicle_outfit.packers.StatTrackerPacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.StatTrackerPacker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### vehicle_outfit.packers.StatTrackerPacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.StatTrackerPacker"
}

**Additional Topics:** Security and Validation, Vehicles, Vehicle Physics and Movement

### vehicle_outfit.packers.StatTrackerPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.StatTrackerPacker"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicle_outfit.packers.StatTrackerPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.StatTrackerPacker"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicle_outfit.packers.getItemByCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.isComponentComplex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.packers.long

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

**Additional Topics:** Localization and Text, Vehicles

### vehicle_outfit.packers.long.bit_length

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
  "owner_class": "vehicle_outfit.packers.long"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.long"
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.pickPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.pickPackers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_outfit.packers.product

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

product(*iterables) --> product object

Cartesian product of input iterables.  Equivalent to nested for-loops.

For example, product(A, B) returns the same as:  ((x,y) for x in A for y in B).
The leftmost iterators are in the outermost for-loop, so the output tuples
cycle in a manner similar to an odometer (with the rightmost element changing
on every iteration).

To compute the product of an iterable with itself, specify the number
of repetitions with the optional repeat keyword argument. For example,
product(A, repeat=4) means the same as product(A, A, A, A).

product('ab', range(3)) --> ('a',0) ('a',1) ('a',2) ('b',0) ('b',1) ('b',2)
product((0,1), (0,1), (0,1)) --> (0,0,0) (0,0,1) (0,1,0) (0,1,1) (1,0,0) ...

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

**Additional Topics:** Controls and Input, Store and Purchases, Vehicles

### vehicle_outfit.packers.product.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.packers.product"
}

**Additional Topics:** Store and Purchases, Vehicles

## Relationships

- vehicle_outfit.packers.StatTrackerPacker - **INHERITS** -> vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.StatTrackerPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.StatTrackerPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.StatTrackerPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.StatTrackerPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.StatTrackerPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.StatTrackerPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.StatTrackerPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.StatTrackerPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.product - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_outfit.packers.product - **DECLARES_METHOD** -> vehicle_outfit.packers.product.next (Runtime class dictionary)
- vehicle_outfit.packers.CamouflageComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.CamouflageComponent - **DECLARES_METHOD** -> vehicle_outfit.packers.CamouflageComponent.toDict (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberPacker - **INHERITS** -> vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.PersonalNumberPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.PersonalNumberPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.PersonalNumberPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.PersonalNumberPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.PersonalNumberPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.PersonalNumberComponent - **DECLARES_METHOD** -> vehicle_outfit.packers.PersonalNumberComponent.isFilled (Runtime class dictionary)
- vehicle_outfit.packers.PersonalNumberComponent - **DECLARES_METHOD** -> vehicle_outfit.packers.PersonalNumberComponent.toDict (Runtime class dictionary)
- vehicle_outfit.packers.DecalPacker - **INHERITS** -> vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.DecalPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.DecalPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.DecalPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.DecalPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.DecalPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.DecalPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.DecalPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.DecalPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalPacker - **INHERITS** -> vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.ProjectionDecalPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.ProjectionDecalPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.ProjectionDecalPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.ProjectionDecalPacker.removePreview (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.ProjectionDecalPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.ProjectionDecalPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_outfit.packers.CustomizationPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.CustomizationPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.CustomizationPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.CustomizationPacker.removePreview (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.CustomizationPacker.create (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.CustomizationPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.CustomizationPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- vehicle_outfit.packers.AttachmentPacker - **INHERITS** -> vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.AttachmentPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.AttachmentPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.AttachmentPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.AttachmentPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.AttachmentPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.AttachmentPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.AttachmentPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.AttachmentPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.PaintPacker - **INHERITS** -> vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.PaintPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.PaintPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.PaintPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.PaintPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.PaintPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.PaintPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.PaintPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.PaintPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_outfit.packers.SequencePacker - **INHERITS** -> vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.SequencePacker - **DECLARES_METHOD** -> vehicle_outfit.packers.SequencePacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.SequencePacker - **DECLARES_METHOD** -> vehicle_outfit.packers.SequencePacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.SequencePacker - **DECLARES_METHOD** -> vehicle_outfit.packers.SequencePacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.SequencePacker - **DECLARES_METHOD** -> vehicle_outfit.packers.SequencePacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.CamouflagePacker - **INHERITS** -> vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.CamouflagePacker - **DECLARES_METHOD** -> vehicle_outfit.packers.CamouflagePacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.CamouflagePacker - **DECLARES_METHOD** -> vehicle_outfit.packers.CamouflagePacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.CamouflagePacker - **DECLARES_METHOD** -> vehicle_outfit.packers.CamouflagePacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.CamouflagePacker - **DECLARES_METHOD** -> vehicle_outfit.packers.CamouflagePacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.PaintComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.PaintComponent - **DECLARES_METHOD** -> vehicle_outfit.packers.PaintComponent.toDict (Runtime class dictionary)
- vehicle_outfit.packers.InsigniaPacker - **INHERITS** -> vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.InsigniaPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.InsigniaPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.InsigniaPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.InsigniaPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.InsigniaPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.InsigniaPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.InsigniaPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.InsigniaPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.InsigniaComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.InsigniaComponent - **DECLARES_METHOD** -> vehicle_outfit.packers.InsigniaComponent.isGunInsignia (Runtime class dictionary)
- vehicle_outfit.packers.AttachmentComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.AttachmentComponent - **DECLARES_METHOD** -> vehicle_outfit.packers.AttachmentComponent.setScaleFactorId (Runtime class dictionary)
- vehicle_outfit.packers.AttachmentComponent - **DECLARES_PROPERTY** -> vehicle_outfit.packers.AttachmentComponent.isRotated (Runtime property descriptor)
- vehicle_outfit.packers.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_outfit.packers.long - **DECLARES_METHOD** -> vehicle_outfit.packers.long.conjugate (Runtime class dictionary)
- vehicle_outfit.packers.long - **DECLARES_METHOD** -> vehicle_outfit.packers.long.bit_length (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.ProjectionDecalComponent - **DECLARES_PROPERTY** -> vehicle_outfit.packers.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- vehicle_outfit.packers.ProjectionDecalComponent - **DECLARES_METHOD** -> vehicle_outfit.packers.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalComponent - **DECLARES_METHOD** -> vehicle_outfit.packers.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- vehicle_outfit.packers.ProjectionDecalComponent - **DECLARES_METHOD** -> vehicle_outfit.packers.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- vehicle_outfit.packers.StatTrackerComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- vehicle_outfit.packers.ModificationPacker - **INHERITS** -> vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- vehicle_outfit.packers.ModificationPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.ModificationPacker.invalidate (Runtime class dictionary)
- vehicle_outfit.packers.ModificationPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.ModificationPacker.getRawComponent (Runtime class dictionary)
- vehicle_outfit.packers.ModificationPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.ModificationPacker.unpack (Runtime class dictionary)
- vehicle_outfit.packers.ModificationPacker - **DECLARES_METHOD** -> vehicle_outfit.packers.ModificationPacker.pack (Runtime class dictionary)
- vehicle_outfit.packers.SequenceComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.DecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.packers.DecalComponent - **DECLARES_METHOD** -> vehicle_outfit.packers.DecalComponent.toDict (Runtime class dictionary)