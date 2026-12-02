# items.components.gun_installation_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/items.components.gun_installation_components
- **Objects:** 10
- **Updated:** 2026-12-02 11:20:08

## Objects

### items.components.gun_installation_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/gun_installation_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "GunInstallationSlot", 
    "absolute_import", 
    "component_constants", 
    "shared_components", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.gun_installation_components.DEFAULT_GUN_INSTALLATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.gun_installation_components.GunInstallationSlot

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

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.gun_installation_components.GunInstallationSlot._GunInstallationSlot__collectObjectSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.gun_installation_components.GunInstallationSlot.getPartSlotNameByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, installationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.gun_installation_components.GunInstallationSlot.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.gun_installation_components.GunInstallationSlot.isMainInstallation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.gun_installation_components.GunInstallationSlot.isMainInstallationIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, installationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.gun_installation_components.GunInstallationSlot.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.gun_installation_components.GunInstallationSlot.partSlotName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- items.components.gun_installation_components.GunInstallationSlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.gun_installation_components.GunInstallationSlot - **DECLARES_PROPERTY** -> items.components.gun_installation_components.GunInstallationSlot.partSlotName (Runtime property descriptor)
- items.components.gun_installation_components.GunInstallationSlot - **DECLARES_PROPERTY** -> items.components.gun_installation_components.GunInstallationSlot.objectSlots (Runtime property descriptor)
- items.components.gun_installation_components.GunInstallationSlot - **DECLARES_METHOD** -> items.components.gun_installation_components.GunInstallationSlot.isMainInstallationIndex (Runtime class dictionary)
- items.components.gun_installation_components.GunInstallationSlot - **DECLARES_METHOD** -> items.components.gun_installation_components.GunInstallationSlot._GunInstallationSlot__collectObjectSlots (Runtime class dictionary)
- items.components.gun_installation_components.GunInstallationSlot - **DECLARES_METHOD** -> items.components.gun_installation_components.GunInstallationSlot.getSlotPrefabs (Runtime class dictionary)
- items.components.gun_installation_components.GunInstallationSlot - **DECLARES_METHOD** -> items.components.gun_installation_components.GunInstallationSlot.getPartSlotNameByIndex (Runtime class dictionary)
- items.components.gun_installation_components.GunInstallationSlot - **DECLARES_METHOD** -> items.components.gun_installation_components.GunInstallationSlot.isMainInstallation (Runtime class dictionary)
- items.components.gun_installation_components - **IMPORTS** -> typing (Runtime module namespace reference)
- items.components.gun_installation_components - **IMPORTS** -> items.components.shared_components (Runtime module namespace reference)
- items.components.gun_installation_components - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)