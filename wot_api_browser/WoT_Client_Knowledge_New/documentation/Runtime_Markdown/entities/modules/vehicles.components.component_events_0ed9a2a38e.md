# vehicles.components.component_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicles.components.component_events
- **Objects:** 5
- **Updated:** 2026-12-02 11:23:22

## Objects

### vehicles.components.component_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/components/component_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ClientEventsContainerCoreIntegration", 
    "VehicleComponentEventsCoreIntegration", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.component_events.ClientEventsContainerCoreIntegration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_attachToEventsContainer"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicles.components.component_events.ClientEventsContainerCoreIntegration._attachToEventsContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_events.ClientEventsContainerCoreIntegration"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicles.components.component_events.VehicleComponentEventsCoreIntegration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_attachToEventsContainer"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerCoreIntegration"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.component_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.component_events.VehicleComponentEventsCoreIntegration"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

## Relationships

- vehicles.components.component_events.ClientEventsContainerCoreIntegration - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.components.component_events.ClientEventsContainerCoreIntegration - **DECLARES_METHOD** -> vehicles.components.component_events.ClientEventsContainerCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- vehicles.components.component_events.VehicleComponentEventsCoreIntegration - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerCoreIntegration (Runtime class __bases__)
- vehicles.components.component_events.VehicleComponentEventsCoreIntegration - **DECLARES_METHOD** -> vehicles.components.component_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- vehicles.components.component_events - **IMPORTS** -> typing (Runtime module namespace reference)