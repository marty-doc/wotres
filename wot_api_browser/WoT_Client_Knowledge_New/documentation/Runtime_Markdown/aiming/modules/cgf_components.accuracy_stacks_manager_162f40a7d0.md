# cgf_components.accuracy_stacks_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/cgf_components.accuracy_stacks_manager
- **Objects:** 20
- **Updated:** 2026-12-02 10:57:52

## Objects

### cgf_components.accuracy_stacks_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/accuracy_stacks_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AccuracyStacksController", 
    "AccuracyStacksMechanicSystem", 
    "AccuracyStacksRTPCComponent", 
    "CGF", 
    "SoundGroups", 
    "absolute_import", 
    "division"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.accuracy_stacks_manager.AccuracyStacksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_abilityState", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.accuracy_stacks_manager.AccuracyStacksController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.accuracy_stacks_manager.AccuracyStacksController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController"
}

**Additional Topics:** Entities and Components, Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.accuracy_stacks_manager.AccuracyStacksController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController"
}

**Additional Topics:** Entities and Components, Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.set_abilityState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AccuracyActivated", 
    "AccuracyControllerAccess", 
    "AccuracyDeactivated", 
    "AccuracyIterate", 
    "Reactions", 
    "_AccuracyStacksMechanicSystem__getAccuracyStacksProgress", 
    "_AccuracyStacksMechanicSystem__setAccuracyStacksRTPC", 
    "commonUpdate", 
    "onAccuracyStacksRTPCAdded", 
    "onAccuracyStacksRTPCProcess", 
    "onAccuracyStacksRTPCRemoved", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__getAccuracyStacksProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, controllerGO, accuracyStacksController)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__setAccuracyStacksRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, accuracyStacksComponent, accuracyStacksController)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, accuracyStacksComponent, accuracyControllerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accuracyStacksComponent, accuracyControllerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accuracyStacksComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.accuracy_stacks_manager.AccuracyStacksRTPCComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCRemoved (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCProcess (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCAdded (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__getAccuracyStacksProgress (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__setAccuracyStacksRTPC (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **DECLARES_PROPERTY** -> cgf_components.accuracy_stacks_manager.AccuracyStacksController.statesEvents (Runtime property descriptor)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksController._collectComponentParams (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksController._onAppearanceReady (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksController.getMechanicState (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksController.onDestroy (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksController.set_abilityState (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksController.getComponentParams (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **DECLARES_METHOD** -> cgf_components.accuracy_stacks_manager.AccuracyStacksController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController - **DECLARES_PROPERTY** -> cgf_components.accuracy_stacks_manager.AccuracyStacksController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.accuracy_stacks_manager.AccuracyStacksRTPCComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.accuracy_stacks_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.accuracy_stacks_manager - **IMPORTS** -> SoundGroups (Runtime module namespace reference)