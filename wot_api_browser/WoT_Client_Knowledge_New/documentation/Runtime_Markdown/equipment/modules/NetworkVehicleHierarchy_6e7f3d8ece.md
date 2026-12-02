# NetworkVehicleHierarchy

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/NetworkVehicleHierarchy
- **Objects:** 35
- **Updated:** 2026-12-02 10:57:00

## Objects

### NetworkVehicleHierarchy

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/NetworkVehicleHierarchy.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "NetworkVehicleHierarchy", 
    "VehicleDynamicComponent", 
    "absolute_import", 
    "createClientVehicleHierarchy", 
    "removeClientVehicleHierarchy"
  ]
}

**Additional Topics:** Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.NetworkVehicleHierarchy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_NetworkVehicleHierarchy__create", 
    "_onAppearanceReady", 
    "onDestroy"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent"
  ]
}

**Additional Topics:** Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.NetworkVehicleHierarchy._NetworkVehicleHierarchy__create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.NetworkVehicleHierarchy"
}

**Additional Topics:** Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.NetworkVehicleHierarchy._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.NetworkVehicleHierarchy"
}

**Additional Topics:** Vehicle Customization, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.NetworkVehicleHierarchy.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.NetworkVehicleHierarchy"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Networking and Protocols

### NetworkVehicleHierarchy.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkVehicleHierarchy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.createClientVehicleHierarchy

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

createClientVehicleHierarchy(arg0: cgf::GameObject, arg1: Slot2NetworkID, arg2: bool) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Vehicles

### NetworkVehicleHierarchy.removeClientVehicleHierarchy

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

removeClientVehicleHierarchy(arg0: cgf::GameObject) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Vehicles

## Relationships

- NetworkVehicleHierarchy.NetworkVehicleHierarchy - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- NetworkVehicleHierarchy.NetworkVehicleHierarchy - **DECLARES_METHOD** -> NetworkVehicleHierarchy.NetworkVehicleHierarchy._onAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.NetworkVehicleHierarchy - **DECLARES_METHOD** -> NetworkVehicleHierarchy.NetworkVehicleHierarchy._NetworkVehicleHierarchy__create (Runtime class dictionary)
- NetworkVehicleHierarchy.NetworkVehicleHierarchy - **DECLARES_METHOD** -> NetworkVehicleHierarchy.NetworkVehicleHierarchy.onDestroy (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_PROPERTY** -> NetworkVehicleHierarchy.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- NetworkVehicleHierarchy.VehicleDynamicComponent - **DECLARES_METHOD** -> NetworkVehicleHierarchy.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)