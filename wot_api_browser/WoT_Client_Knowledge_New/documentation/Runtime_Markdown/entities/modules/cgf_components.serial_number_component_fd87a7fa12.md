# cgf_components.serial_number_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.serial_number_component
- **Objects:** 27
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.serial_number_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/serial_number_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "DecalComponent", 
    "EntityGOSync", 
    "SerialNumberComponent", 
    "SerialNumberComponentSystem", 
    "SerialNumberSwitcher", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "loadAppearancePrefab", 
    "partial", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.serial_number_component.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.serial_number_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.serial_number_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.serial_number_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.serial_number_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.serial_number_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.serial_number_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.serial_number_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.serial_number_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.serial_number_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.serial_number_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.serial_number_component.DecalComponent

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.serial_number_component.DecalComponent.getStickerCount

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getStickerCount(self: GenericComponents.DecalComponent) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.serial_number_component.DecalComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Timers and Scheduling

### cgf_components.serial_number_component.DecalComponent.partHandle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.serial_number_component.DecalComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.serial_number_component.DecalComponent.receiver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.serial_number_component.DecalComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.serial_number_component.DecalComponent.receiverId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.serial_number_component.DecalComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.serial_number_component.DecalComponent.setCounterStickerValue

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setCounterStickerValue(self: GenericComponents.DecalComponent, arg0: int, arg1: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.serial_number_component.DecalComponent"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.serial_number_component.EntityGOSync

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "entity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.serial_number_component.EntityGOSync.entity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.serial_number_component.EntityGOSync"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.serial_number_component.SerialNumberComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "counterValue", 
    "decalComponent", 
    "decalCount", 
    "domain", 
    "editorTitle", 
    "splitNumber"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.serial_number_component.SerialNumberComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT_NUMBER", 
    "DecalAccess", 
    "EntityGOSyncAccess", 
    "NumberActivated", 
    "Reactions", 
    "SwitcherActivated", 
    "_SerialNumberComponentSystem__getSerialNumberValue", 
    "_SerialNumberComponentSystem__getVehicle", 
    "_SerialNumberComponentSystem__onLoaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__getSerialNumberValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.serial_number_component.SerialNumberComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.serial_number_component.SerialNumberComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counterValue, root, _, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.serial_number_component.SerialNumberComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.serial_number_component.SerialNumberComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.serial_number_component.SerialNumberComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.serial_number_component.SerialNumberSwitcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "getPrefabPath", 
    "lamp3digits", 
    "lamp4digits", 
    "lamp5digits"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.serial_number_component.SerialNumberSwitcher.getPrefabPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counterValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.serial_number_component.SerialNumberSwitcher"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### cgf_components.serial_number_component.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.serial_number_component.loadAppearancePrefab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.serial_number_component.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.serial_number_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components.serial_number_component.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.serial_number_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.serial_number_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.serial_number_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.serial_number_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.serial_number_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.serial_number_component.ComponentProperty - **DECLARES_METHOD** -> cgf_components.serial_number_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.serial_number_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.serial_number_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.serial_number_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.serial_number_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.serial_number_component.SerialNumberComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.serial_number_component.SerialNumberComponentSystem - **DECLARES_METHOD** -> cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__getSerialNumberValue (Runtime class dictionary)
- cgf_components.serial_number_component.SerialNumberComponentSystem - **DECLARES_METHOD** -> cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__onLoaded (Runtime class dictionary)
- cgf_components.serial_number_component.SerialNumberComponentSystem - **DECLARES_METHOD** -> cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__getVehicle (Runtime class dictionary)
- cgf_components.serial_number_component.SerialNumberComponentSystem - **DECLARES_METHOD** -> cgf_components.serial_number_component.SerialNumberComponentSystem.update (Runtime class dictionary)
- cgf_components.serial_number_component.SerialNumberComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.serial_number_component.EntityGOSync - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.serial_number_component.EntityGOSync - **DECLARES_PROPERTY** -> cgf_components.serial_number_component.EntityGOSync.entity (Runtime property descriptor)
- cgf_components.serial_number_component.SerialNumberSwitcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.serial_number_component.SerialNumberSwitcher - **DECLARES_METHOD** -> cgf_components.serial_number_component.SerialNumberSwitcher.getPrefabPath (Runtime class dictionary)
- cgf_components.serial_number_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.serial_number_component.DecalComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.serial_number_component.DecalComponent - **DECLARES_METHOD** -> cgf_components.serial_number_component.DecalComponent.getStickerCount (Runtime class dictionary)
- cgf_components.serial_number_component.DecalComponent - **DECLARES_METHOD** -> cgf_components.serial_number_component.DecalComponent.setCounterStickerValue (Runtime class dictionary)
- cgf_components.serial_number_component.DecalComponent - **DECLARES_PROPERTY** -> cgf_components.serial_number_component.DecalComponent.receiver (Runtime property descriptor)
- cgf_components.serial_number_component.DecalComponent - **DECLARES_PROPERTY** -> cgf_components.serial_number_component.DecalComponent.partHandle (Runtime property descriptor)
- cgf_components.serial_number_component.DecalComponent - **DECLARES_PROPERTY** -> cgf_components.serial_number_component.DecalComponent.receiverId (Runtime property descriptor)