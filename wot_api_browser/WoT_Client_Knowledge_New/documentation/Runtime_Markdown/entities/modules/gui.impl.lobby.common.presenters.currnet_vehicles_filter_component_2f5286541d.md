# gui.impl.lobby.common.presenters.currnet_vehicles_filter_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.impl.lobby.common.presenters.currnet_vehicles_filter_component
- **Objects:** 23
- **Updated:** 2026-12-02 11:11:09

## Objects

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/common/presenters/currnet_vehicles_filter_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CurrentVehicleFilterComponent", 
    "Event", 
    "IItemsCache", 
    "IVehicleFilter", 
    "_logger", 
    "dependency", 
    "g_currentVehicle", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CurrentVehicleFilterComponent__createVehiclesDict", 
    "_CurrentVehicleFilterComponent__onVehicleChanged", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__createVehiclesDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onDiff", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__createVehiclesDict (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.vehicles (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent._CurrentVehicleFilterComponent__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.criteria (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.CurrentVehicleFilterComponent.destroy (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.criteria (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.destroy (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IVehicleFilter.vehicles (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.currnet_vehicles_filter_component.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.currnet_vehicles_filter_component - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)