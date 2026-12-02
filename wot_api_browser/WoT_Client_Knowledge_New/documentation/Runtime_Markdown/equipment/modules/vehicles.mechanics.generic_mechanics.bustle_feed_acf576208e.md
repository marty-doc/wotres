# vehicles.mechanics.generic_mechanics.bustle_feed

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.bustle_feed
- **Objects:** 30
- **Updated:** 2026-12-02 11:23:24

## Objects

### vehicles.mechanics.generic_mechanics.bustle_feed

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BustleFeedAmmoMode", 
    "BustleFeedAmmoState", 
    "BustleFeedComponentParams", 
    "BustleFeedState", 
    "BustleFeedStatesEvents", 
    "DEFAULT_BUSTLE_FEED_PARAMS", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "activateEventsContainer", 
    "createBustleFeedStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "mechanic_models", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode", 
    "isActiveBustleFeed", 
    "isBustleFeedReloadModifierActive", 
    "isBustleShotShell"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isActiveBustleFeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isBustleFeedReloadModifierActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isBustleShotShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BustleFeedAmmoState__canChangeCurrentShell", 
    "canChangeVehicleSetting", 
    "getAmmoMode", 
    "getShellReloadTimes"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "activationTime", 
    "fromMechanicParams", 
    "modifiedShells", 
    "shotReloadFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.activationTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.modifiedShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.shotReloadFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isSwitchState", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.isSwitchState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createCoreIntegration", 
    "processReloadTriggered"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
    "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents.processReloadTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shell, side, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.DEFAULT_BUSTLE_FEED_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_BustleFeedComponentParams__activationTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BustleFeedComponentParams__shotReloadFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_BustleFeedComponentParams__modifiedShells", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.createBustleFeedStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.bustle_feed - **IMPORTS** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState - **INHERITS** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.isSwitchState (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isBustleShotShell (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isBustleFeedReloadModifierActive (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isActiveBustleFeed (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents - **INHERITS** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents.processReloadTriggered (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed - **IMPORTS** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.bustle_feed - **IMPORTS** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.shotReloadFactor (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.modifiedShells (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.activationTime (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.bustle_feed - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams (Instance found in module global namespace)