# vehicle_systems.components.decal_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/vehicle_systems.components.decal_manager
- **Objects:** 20
- **Updated:** 2026-12-02 11:23:20

## Objects

### vehicle_systems.components.decal_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/decal_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CGF", 
    "DecalComponent", 
    "DecalComponentSystem", 
    "GenericComponents", 
    "GpuDecals", 
    "SlotMarkerComponent", 
    "TankPartIndexes", 
    "TankPartNames", 
    "absolute_import", 
    "findParentVehicleAppearance"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.decal_manager.DecalComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getStickerCount", 
    "partHandle", 
    "receiver", 
    "receiverId", 
    "setCounterStickerValue"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.decal_manager.DecalComponent.getStickerCount

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getStickerCount(self: GenericComponents.DecalComponent) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.decal_manager.DecalComponent.partHandle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.decal_manager.DecalComponent.receiver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.decal_manager.DecalComponent.receiverId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.decal_manager.DecalComponent.setCounterStickerValue

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setCounterStickerValue(self: GenericComponents.DecalComponent, arg0: int, arg1: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponent"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.components.decal_manager.DecalComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DecalActivated", 
    "DecalComponentAccess", 
    "DecalReceiverActivated", 
    "DecalReceiverDeactivated", 
    "DecalReceiverWithSlotActivated", 
    "Reactions", 
    "ReceiverAccess", 
    "_DecalComponentSystem__bindReceiver", 
    "_DecalComponentSystem__isReceiverBinded", 
    "_DecalComponentSystem__unbindReceiver", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__bindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (decal, receiver, receiverAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__isReceiverBinded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (decal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__unbindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (decal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.decal_manager.DecalComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.decal_manager.SlotMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "slotName"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### vehicle_systems.components.decal_manager.SlotMarkerComponent.slotName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.decal_manager.SlotMarkerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### vehicle_systems.components.decal_manager.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.components.decal_manager.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.decal_manager.TankPartIndexes"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.components.decal_manager.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.components.decal_manager.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.decal_manager.TankPartNames"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.components.decal_manager.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.decal_manager.TankPartNames"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.components.decal_manager.findParentVehicleAppearance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- vehicle_systems.components.decal_manager - **IMPORTS** -> GpuDecals (Runtime module namespace reference)
- vehicle_systems.components.decal_manager.SlotMarkerComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.decal_manager.SlotMarkerComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.decal_manager.SlotMarkerComponent.slotName (Runtime property descriptor)
- vehicle_systems.components.decal_manager.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.decal_manager.TankPartIndexes - **DECLARES_METHOD** -> vehicle_systems.components.decal_manager.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.components.decal_manager.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.decal_manager.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.components.decal_manager.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.components.decal_manager.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.components.decal_manager.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.components.decal_manager - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- vehicle_systems.components.decal_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.components.decal_manager.DecalComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.decal_manager.DecalComponent - **DECLARES_METHOD** -> vehicle_systems.components.decal_manager.DecalComponent.getStickerCount (Runtime class dictionary)
- vehicle_systems.components.decal_manager.DecalComponent - **DECLARES_METHOD** -> vehicle_systems.components.decal_manager.DecalComponent.setCounterStickerValue (Runtime class dictionary)
- vehicle_systems.components.decal_manager.DecalComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.decal_manager.DecalComponent.receiver (Runtime property descriptor)
- vehicle_systems.components.decal_manager.DecalComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.decal_manager.DecalComponent.partHandle (Runtime property descriptor)
- vehicle_systems.components.decal_manager.DecalComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.decal_manager.DecalComponent.receiverId (Runtime property descriptor)
- vehicle_systems.components.decal_manager.DecalComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.decal_manager.DecalComponentSystem - **DECLARES_METHOD** -> vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__unbindReceiver (Runtime class dictionary)
- vehicle_systems.components.decal_manager.DecalComponentSystem - **DECLARES_METHOD** -> vehicle_systems.components.decal_manager.DecalComponentSystem.update (Runtime class dictionary)
- vehicle_systems.components.decal_manager.DecalComponentSystem - **DECLARES_METHOD** -> vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__bindReceiver (Runtime class dictionary)
- vehicle_systems.components.decal_manager.DecalComponentSystem - **DECLARES_METHOD** -> vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__isReceiverBinded (Runtime class dictionary)