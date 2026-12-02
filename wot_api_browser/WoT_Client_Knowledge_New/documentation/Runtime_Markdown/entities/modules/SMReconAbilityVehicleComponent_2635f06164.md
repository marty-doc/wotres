# SMReconAbilityVehicleComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/SMReconAbilityVehicleComponent
- **Objects:** 19
- **Updated:** 2026-12-02 10:57:03

## Objects

### SMReconAbilityVehicleComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SMReconAbilityVehicleComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "Event", 
    "R", 
    "RECON_ABILITY", 
    "SMReconAbilityVehicleComponent", 
    "STAGES", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### SMReconAbilityVehicleComponent.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityVehicleComponent.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### SMReconAbilityVehicleComponent.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### SMReconAbilityVehicleComponent.RECON_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

smn_recon_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EQUIPMENT_NAME", 
    "_onEquipmentUpdated", 
    "onDestroy", 
    "onSMReconAbilityActivated"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent._onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent.onSMReconAbilityActivated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SMReconAbilityVehicleComponent.STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVATING", 
    "DEACTIVATING", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.EQUIPMENT_STAGES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- SMReconAbilityVehicleComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMReconAbilityVehicleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMReconAbilityVehicleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMReconAbilityVehicleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMReconAbilityVehicleComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMReconAbilityVehicleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMReconAbilityVehicleComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMReconAbilityVehicleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMReconAbilityVehicleComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMReconAbilityVehicleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMReconAbilityVehicleComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMReconAbilityVehicleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMReconAbilityVehicleComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMReconAbilityVehicleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMReconAbilityVehicleComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMReconAbilityVehicleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMReconAbilityVehicleComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent - **DECLARES_METHOD** -> SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent.onSMReconAbilityActivated (Runtime class dictionary)
- SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent - **DECLARES_METHOD** -> SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent._onEquipmentUpdated (Runtime class dictionary)
- SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent - **DECLARES_METHOD** -> SMReconAbilityVehicleComponent.SMReconAbilityVehicleComponent.onDestroy (Runtime class dictionary)
- SMReconAbilityVehicleComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- SMReconAbilityVehicleComponent.STAGES - **INHERITS** -> constants.EQUIPMENT_STAGES (Runtime class __bases__)
- SMReconAbilityVehicleComponent.STAGES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- SMReconAbilityVehicleComponent.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- SMReconAbilityVehicleComponent.Event - **DECLARES_METHOD** -> SMReconAbilityVehicleComponent.Event.clear (Runtime class dictionary)