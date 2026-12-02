# cgf_components_common.managers.state_managers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components_common.managers.state_managers
- **Objects:** 16
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_components_common.managers.state_managers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/cgf_components_common/managers/state_managers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CGF", 
    "EHealthGradation", 
    "HealthComponent", 
    "HealthGradationComponent", 
    "IS_UNKNOWN", 
    "StateSwitcherComponent", 
    "StateSwitcherSystem", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "partial"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.managers.state_managers.EHealthGradation

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  GREEN_ZONE

  RED_ZONE

  YELLOW_ZONE

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "GREEN_ZONE", 
    "RED_ZONE", 
    "YELLOW_ZONE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components_common.managers.state_managers.EHealthGradation.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.managers.state_managers.EHealthGradation"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components_common.managers.state_managers.HealthComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "health", 
    "maxHealth", 
    "set_health"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "cgf_components_common.state_components.HealthComponentDescriptor"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components_common.managers.state_managers.HealthComponent.set_health

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.managers.state_managers.HealthComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components_common.managers.state_managers.HealthGradationComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getHealthZone"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components_common.managers.state_managers.HealthGradationComponent.getHealthZone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getHealthZone(self: GenericComponents.HealthGradationComponent, health: int = 0, maxHealth: int = 0) -> GenericComponents.EHealthGradation

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.managers.state_managers.HealthGradationComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components_common.managers.state_managers.IS_UNKNOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.managers.state_managers.StateSwitcherComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CRITICAL_STATE", 
    "DAMAGED_STATE", 
    "NONE_STATE", 
    "NORMAL_STATE", 
    "getState", 
    "requestState"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.managers.state_managers.StateSwitcherComponent.getState

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getState(self: GenericComponents.StateSwitcherComponent) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.managers.state_managers.StateSwitcherComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.managers.state_managers.StateSwitcherComponent.requestState

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.managers.state_managers.StateSwitcherComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### cgf_components_common.managers.state_managers.StateSwitcherSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "GradationAccess", 
    "Reactions", 
    "StateAccess", 
    "StateActivated", 
    "StateDeactivated", 
    "_StateSwitcherSystem__onHealthChanged", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.managers.state_managers.StateSwitcherSystem._StateSwitcherSystem__onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, old, health, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.managers.state_managers.StateSwitcherSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.managers.state_managers.StateSwitcherSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.managers.state_managers.StateSwitcherSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.managers.state_managers._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### cgf_components_common.managers.state_managers.partial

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

## Relationships

- cgf_components_common.managers.state_managers - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components_common.managers.state_managers.StateSwitcherComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components_common.managers.state_managers.StateSwitcherComponent - **DECLARES_METHOD** -> cgf_components_common.managers.state_managers.StateSwitcherComponent.getState (Runtime class dictionary)
- cgf_components_common.managers.state_managers.StateSwitcherComponent - **DECLARES_METHOD** -> cgf_components_common.managers.state_managers.StateSwitcherComponent.requestState (Runtime class dictionary)
- cgf_components_common.managers.state_managers.StateSwitcherSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components_common.managers.state_managers.StateSwitcherSystem - **DECLARES_METHOD** -> cgf_components_common.managers.state_managers.StateSwitcherSystem.update (Runtime class dictionary)
- cgf_components_common.managers.state_managers.StateSwitcherSystem - **DECLARES_METHOD** -> cgf_components_common.managers.state_managers.StateSwitcherSystem._StateSwitcherSystem__onHealthChanged (Runtime class dictionary)
- cgf_components_common.managers.state_managers.HealthGradationComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components_common.managers.state_managers.HealthGradationComponent - **DECLARES_METHOD** -> cgf_components_common.managers.state_managers.HealthGradationComponent.getHealthZone (Runtime class dictionary)
- cgf_components_common.managers.state_managers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components_common.managers.state_managers.EHealthGradation - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- cgf_components_common.managers.state_managers.EHealthGradation - **DECLARES_PROPERTY** -> cgf_components_common.managers.state_managers.EHealthGradation.name (Runtime property descriptor)
- cgf_components_common.managers.state_managers.HealthComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- cgf_components_common.managers.state_managers.HealthComponent - **INHERITS** -> cgf_components_common.state_components.HealthComponentDescriptor (Runtime class __bases__)
- cgf_components_common.managers.state_managers.HealthComponent - **DECLARES_METHOD** -> cgf_components_common.managers.state_managers.HealthComponent.set_health (Runtime class dictionary)
- cgf_components_common.managers.state_managers.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.managers.state_managers - **IMPORTS** -> CGF (Runtime module namespace reference)