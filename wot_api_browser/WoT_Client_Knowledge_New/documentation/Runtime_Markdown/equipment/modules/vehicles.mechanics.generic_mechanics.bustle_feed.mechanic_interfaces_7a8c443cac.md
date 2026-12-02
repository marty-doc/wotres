# vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces
- **Objects:** 5
- **Updated:** 2026-12-02 11:23:24

## Objects

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IBustleFeedEventsLogic", 
    "IBustleFeedListenerLogic", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onReloadTriggered", 
    "processReloadTriggered"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic.processReloadTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shell, side, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onReloadTriggered"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic.onReloadTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shell, side, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic.onReloadTriggered (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic.processReloadTriggered (Runtime class dictionary)