# fun_random.gui.feature.sub_systems.fun_subscription

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.feature.sub_systems.fun_subscription
- **Objects:** 46
- **Updated:** 2026-12-02 10:59:26

## Objects

### fun_random.gui.feature.sub_systems.fun_subscription

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_subscription.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "EventBridge", 
    "FunEventScope", 
    "FunEventType", 
    "FunSubscription", 
    "IFunRandomController", 
    "SuspendedEvent", 
    "SuspendedEventManager", 
    "absolute_import", 
    "events", 
    "g_funEventBus", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.EventBridge

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EventBridge__event", 
    "_EventBridge__scope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunEventScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DEFAULT", 
    "DESIRABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunEventScope._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunEventScope"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "PROGRESSION_TICK", 
    "PROGRESSION_UPDATE", 
    "SUB_SELECTION", 
    "SUB_SETTINGS", 
    "SUB_STATUS_TICK", 
    "SUB_STATUS_UPDATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunEventType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunEventType"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_FunSubscription__addSubModesListener", 
    "addListener", 
    "clear", 
    "fini", 
    "handleEvent", 
    "removeListener", 
    "resume", 
    "startCoreNotifications", 
    "suspend"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubscription"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription._FunSubscription__addSubModesListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

**Additional Topics:** User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

**Additional Topics:** User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.handleEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

**Additional Topics:** User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.startCoreNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

**Additional Topics:** User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SuspendedEvent__manager", 
    "clear"
  ], 
  "bases": [
    "Event.Event"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SuspendedEventManager__isSuspended", 
    "_SuspendedEventManager__suspendedEvents", 
    "clear", 
    "isSuspended", 
    "resume", 
    "suspend", 
    "suspendEvent"
  ], 
  "bases": [
    "Event.EventManager"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.suspendEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, e, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

## Relationships

- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.EventBridge - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.FunEventType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.FunEventType - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.FunEventType._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_subscription.FunEventScope - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.FunEventScope - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.FunEventScope._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription - **INHERITS** -> skeletons.gui.game_control.IFunSubscription (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.addListener (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.suspend (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.resume (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.handleEvent (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.startCoreNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription._FunSubscription__addSubModesListener (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.removeListener (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager - **INHERITS** -> Event.EventManager (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.suspendEvent (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.suspend (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.resume (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.isSuspended (Runtime class dictionary)