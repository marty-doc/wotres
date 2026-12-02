# serializable_types.customizations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/serializable_types.customizations
- **Objects:** 42
- **Updated:** 2026-12-02 11:22:41

## Objects

### serializable_types.customizations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serializable_types/customizations/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AttachmentComponent", 
    "CUSTOMIZATION_CLASSES", 
    "CUSTOMIZATION_CLASS_LIST", 
    "CamouflageComponent", 
    "CustomizationOutfit", 
    "DecalComponent", 
    "InsigniaComponent", 
    "PaintComponent", 
    "PersonalNumberComponent", 
    "ProjectionDecalComponent", 
    "SequenceComponent", 
    "SerializableComponentChildType", 
    "StatTrackerComponent", 
    "absolute_import", 
    "attachment", 
    "camouflage", 
    "customization_outfit", 
    "decal", 
    "getAllItemsFromOutfit", 
    "insignia", 
    "paint", 
    "parseC11sComponentDescr", 
    "parseCompDescr", 
    "personal_number", 
    "projection_decal", 
    "sequence", 
    "stat_tracker"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.AttachmentComponent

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

### serializable_types.customizations.AttachmentComponent.isRotated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.AttachmentComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.AttachmentComponent.setScaleFactorId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemScaleFactorId, slotScaleFactorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.AttachmentComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.CamouflageComponent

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

### serializable_types.customizations.CamouflageComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CamouflageComponent"
}

### serializable_types.customizations.CustomizationOutfit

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

### serializable_types.customizations.CustomizationOutfit.applyAreaBitmaskToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.applyDiff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.countComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.dismountComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.dismountUnsuitableComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, oldVehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.empty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.getDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.getGunInsignias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.getInvisibilityCamouflageId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Detection and Visibility

### serializable_types.customizations.CustomizationOutfit.makeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.removeComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.shrinkAreaBitmask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.slotIdToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.CustomizationOutfit.wipe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.DecalComponent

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

### serializable_types.customizations.DecalComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.DecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.InsigniaComponent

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

### serializable_types.customizations.InsigniaComponent.isGunInsignia

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.InsigniaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.PaintComponent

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

### serializable_types.customizations.PaintComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.PaintComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.PersonalNumberComponent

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

### serializable_types.customizations.PersonalNumberComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.PersonalNumberComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.PersonalNumberComponent.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.PersonalNumberComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.ProjectionDecalComponent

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

### serializable_types.customizations.ProjectionDecalComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.ProjectionDecalComponent.isMirroredHorizontally

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.ProjectionDecalComponent.isMirroredVertically

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serializable_types.customizations.ProjectionDecalComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### serializable_types.customizations.ProjectionDecalComponent.matchingTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serializable_types.customizations.ProjectionDecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.SequenceComponent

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

### serializable_types.customizations.SerializableComponentChildType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.StatTrackerComponent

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

### serializable_types.customizations.getAllItemsFromOutfit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### serializable_types.customizations.parseC11sComponentDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customizationElementCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### serializable_types.customizations.parseCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (CUSTOMIZATION_CLASSES, customizationElementCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- serializable_types.customizations - **IMPORTS** -> serializable_types.customizations.insignia (Runtime module namespace reference)
- serializable_types.customizations.ProjectionDecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.ProjectionDecalComponent - **DECLARES_PROPERTY** -> serializable_types.customizations.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- serializable_types.customizations.ProjectionDecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.ProjectionDecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- serializable_types.customizations.ProjectionDecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- serializable_types.customizations - **IMPORTS** -> serializable_types.customizations.sequence (Runtime module namespace reference)
- serializable_types.customizations - **IMPORTS** -> serializable_types.customizations.projection_decal (Runtime module namespace reference)
- serializable_types.customizations - **IMPORTS** -> serializable_types.customizations.customization_outfit (Runtime module namespace reference)
- serializable_types.customizations - **IMPORTS** -> serializable_types.customizations.personal_number (Runtime module namespace reference)
- serializable_types.customizations.InsigniaComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.InsigniaComponent - **DECLARES_METHOD** -> serializable_types.customizations.InsigniaComponent.isGunInsignia (Runtime class dictionary)
- serializable_types.customizations.StatTrackerComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.CamouflageComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.CamouflageComponent - **DECLARES_METHOD** -> serializable_types.customizations.CamouflageComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.AttachmentComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.AttachmentComponent - **DECLARES_METHOD** -> serializable_types.customizations.AttachmentComponent.setScaleFactorId (Runtime class dictionary)
- serializable_types.customizations.AttachmentComponent - **DECLARES_PROPERTY** -> serializable_types.customizations.AttachmentComponent.isRotated (Runtime property descriptor)
- serializable_types.customizations.CustomizationOutfit - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.removeComponents (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.countComponents (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.removeComponent (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.wipe (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.applyDiff (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_PROPERTY** -> serializable_types.customizations.CustomizationOutfit.empty (Runtime property descriptor)
- serializable_types.customizations.CustomizationOutfit - **DECLARES_METHOD** -> serializable_types.customizations.CustomizationOutfit.getDiff (Runtime class dictionary)
- serializable_types.customizations - **IMPORTS** -> serializable_types.customizations.camouflage (Runtime module namespace reference)
- serializable_types.customizations - **IMPORTS** -> serializable_types.customizations.stat_tracker (Runtime module namespace reference)
- serializable_types.customizations - **IMPORTS** -> serializable_types.customizations.paint (Runtime module namespace reference)
- serializable_types.customizations - **IMPORTS** -> serializable_types.customizations.decal (Runtime module namespace reference)
- serializable_types.customizations.PersonalNumberComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.PersonalNumberComponent - **DECLARES_METHOD** -> serializable_types.customizations.PersonalNumberComponent.isFilled (Runtime class dictionary)
- serializable_types.customizations.PersonalNumberComponent - **DECLARES_METHOD** -> serializable_types.customizations.PersonalNumberComponent.toDict (Runtime class dictionary)
- serializable_types.customizations - **IMPORTS** -> serializable_types.customizations.attachment (Runtime module namespace reference)
- serializable_types.customizations.SequenceComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.DecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.DecalComponent - **DECLARES_METHOD** -> serializable_types.customizations.DecalComponent.toDict (Runtime class dictionary)
- serializable_types.customizations.PaintComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serializable_types.customizations.PaintComponent - **DECLARES_METHOD** -> serializable_types.customizations.PaintComponent.toDict (Runtime class dictionary)