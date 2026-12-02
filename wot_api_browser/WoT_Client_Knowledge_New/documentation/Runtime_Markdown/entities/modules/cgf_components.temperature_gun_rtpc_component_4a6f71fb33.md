# cgf_components.temperature_gun_rtpc_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.temperature_gun_rtpc_component
- **Objects:** 29
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.temperature_gun_rtpc_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/temperature_gun_rtpc_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "IS_CLIENT", 
    "SoundGroups", 
    "TemperatureGunController", 
    "TemperatureGunMechanicSystem", 
    "TemperatureGunRTPCComponent", 
    "absolute_import", 
    "registerComponent", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.ComponentProperty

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

### cgf_components.temperature_gun_rtpc_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_TemperatureGunController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_stateStatus", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController._TemperatureGunController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Reactions", 
    "TemperatureControllerAccess", 
    "TemperatureGunActivated", 
    "TemperatureGunDeactivated", 
    "TemperatureGunIterate", 
    "_TemperatureGunMechanicSystem__getTemperatureGunProgress", 
    "_TemperatureGunMechanicSystem__resolveController", 
    "_TemperatureGunMechanicSystem__setGunTemperature", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__getTemperatureGunProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__resolveController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rtpc, go, controllerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__setGunTemperature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rtpc, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.temperature_gun_rtpc_component.TemperatureGunRTPCComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "RTPCName", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.temperature_gun_rtpc_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__resolveController (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__getTemperatureGunProgress (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__setGunTemperature (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunRTPCComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.temperature_gun_rtpc_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.temperature_gun_rtpc_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component.ComponentProperty - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.temperature_gun_rtpc_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.temperature_gun_rtpc_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **INHERITS** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController.onCollectAmmoStates (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_PROPERTY** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController.statesEvents (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController.getMechanicState (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onAppearanceReady (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController._collectComponentParams (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController.onDestroy (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onComponentAvatarUpdate (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController.getComponentParams (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_PROPERTY** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController._TemperatureGunController__updateMechanicState (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController - **DECLARES_METHOD** -> cgf_components.temperature_gun_rtpc_component.TemperatureGunController.set_stateStatus (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.temperature_gun_rtpc_component - **IMPORTS** -> SoundGroups (Runtime module namespace reference)