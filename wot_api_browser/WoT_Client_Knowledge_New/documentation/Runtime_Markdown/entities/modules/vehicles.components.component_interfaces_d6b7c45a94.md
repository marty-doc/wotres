# vehicles.components.component_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicles.components.component_interfaces
- **Objects:** 18
- **Updated:** 2026-12-02 11:23:22

## Objects

### vehicles.components.component_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/components/component_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPOSITION_ROOT_SLOT_NAME", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "GunInstallationSlot", 
    "IVehicleGunSlotComponent", 
    "IVehicleSlotComponent", 
    "ReprInjector", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.DEFAULT_GUN_INSTALLATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.GunInstallationSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_GunInstallationSlot__collectObjectSlots", 
    "_GunInstallationSlot__objectSlots", 
    "getPartSlotNameByIndex", 
    "getSlotPrefabs", 
    "gun", 
    "installationIndex", 
    "isMainInstallation", 
    "isMainInstallationIndex", 
    "objectSlots", 
    "partSlotName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.GunInstallationSlot._GunInstallationSlot__collectObjectSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.GunInstallationSlot.getPartSlotNameByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, installationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.GunInstallationSlot.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.GunInstallationSlot.isMainInstallation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.GunInstallationSlot.isMainInstallationIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, installationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.GunInstallationSlot.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.GunInstallationSlot.partSlotName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.IVehicleGunSlotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getGunInstallationIndex", 
    "getVehicleSlotName"
  ], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_interfaces.IVehicleGunSlotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.IVehicleGunSlotComponent.getVehicleSlotName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_interfaces.IVehicleGunSlotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.IVehicleSlotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehicleSlotName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.IVehicleSlotComponent.getVehicleSlotName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_interfaces.IVehicleSlotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_interfaces.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.component_interfaces.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_interfaces.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- vehicles.components.component_interfaces.GunInstallationSlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.components.component_interfaces.GunInstallationSlot - **DECLARES_PROPERTY** -> vehicles.components.component_interfaces.GunInstallationSlot.partSlotName (Runtime property descriptor)
- vehicles.components.component_interfaces.GunInstallationSlot - **DECLARES_PROPERTY** -> vehicles.components.component_interfaces.GunInstallationSlot.objectSlots (Runtime property descriptor)
- vehicles.components.component_interfaces.GunInstallationSlot - **DECLARES_METHOD** -> vehicles.components.component_interfaces.GunInstallationSlot.isMainInstallationIndex (Runtime class dictionary)
- vehicles.components.component_interfaces.GunInstallationSlot - **DECLARES_METHOD** -> vehicles.components.component_interfaces.GunInstallationSlot._GunInstallationSlot__collectObjectSlots (Runtime class dictionary)
- vehicles.components.component_interfaces.GunInstallationSlot - **DECLARES_METHOD** -> vehicles.components.component_interfaces.GunInstallationSlot.getSlotPrefabs (Runtime class dictionary)
- vehicles.components.component_interfaces.GunInstallationSlot - **DECLARES_METHOD** -> vehicles.components.component_interfaces.GunInstallationSlot.getPartSlotNameByIndex (Runtime class dictionary)
- vehicles.components.component_interfaces.GunInstallationSlot - **DECLARES_METHOD** -> vehicles.components.component_interfaces.GunInstallationSlot.isMainInstallation (Runtime class dictionary)
- vehicles.components.component_interfaces.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.components.component_interfaces.ReprInjector - **DECLARES_METHOD** -> vehicles.components.component_interfaces.ReprInjector.simple (Runtime class dictionary)
- vehicles.components.component_interfaces.ReprInjector - **DECLARES_METHOD** -> vehicles.components.component_interfaces.ReprInjector.withParent (Runtime class dictionary)
- vehicles.components.component_interfaces.IVehicleSlotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.components.component_interfaces.IVehicleSlotComponent - **DECLARES_METHOD** -> vehicles.components.component_interfaces.IVehicleSlotComponent.getVehicleSlotName (Runtime class dictionary)
- vehicles.components.component_interfaces.IVehicleGunSlotComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- vehicles.components.component_interfaces.IVehicleGunSlotComponent - **DECLARES_METHOD** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex (Runtime class dictionary)
- vehicles.components.component_interfaces.IVehicleGunSlotComponent - **DECLARES_METHOD** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent.getVehicleSlotName (Runtime class dictionary)