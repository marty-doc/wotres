# fun_random.gui.feature.sub_systems.fun_sub_modes_holder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.sub_systems.fun_sub_modes_holder
- **Objects:** 57
- **Updated:** 2026-12-02 10:59:26

## Objects

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "FUN_EVENT_ID_KEY", 
    "FunEventScope", 
    "FunEventType", 
    "FunSelectionEvent", 
    "FunSubModeBroadcast", 
    "FunSubModesEvent", 
    "FunSubModesHolder", 
    "IFunRandomController", 
    "UNKNOWN_EVENT_ID", 
    "absolute_import", 
    "createByAvatar", 
    "createFunSubMode", 
    "operator", 
    "skipNoSubModesAction", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FUN_EVENT_ID_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funEventID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventScope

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventScope._member_type_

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
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventScope"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventType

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventType._member_type_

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
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventType"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSelectionEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModeBroadcast

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "START_NOTIFICATION", 
    "STOP_NOTIFICATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModeBroadcast._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModeBroadcast"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_FunSubModesHolder__createSubModes", 
    "_FunSubModesHolder__destroySubModes", 
    "_FunSubModesHolder__invalidateSubModes", 
    "_FunSubModesHolder__invokeSubModesEvent", 
    "_FunSubModesHolder__invokeSubModesMethod", 
    "_FunSubModesHolder__onSubModeEvent", 
    "_FunSubModesHolder__setDesiredSubMode", 
    "clear", 
    "fini", 
    "getBattleSubMode", 
    "getBattleSubModeID", 
    "getDesiredSubMode", 
    "getDesiredSubModeID", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesIDs", 
    "setDesiredSubModeID", 
    "startNotification", 
    "stopNotification", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubModesHolder"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__createSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, subModesToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__destroySubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, subModesToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invalidateSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, subModesToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Security and Validation

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invokeSubModesEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, subModesToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invokeSubModesMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__onSubModeEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__setDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getBattleSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubModesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevSettings, newSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.UNKNOWN_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.createByAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.createFunSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subModeSettings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.skipNoSubModesAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

## Relationships

- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSelectionEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventType - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventType._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModeBroadcast - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModeBroadcast - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModeBroadcast._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **INHERITS** -> skeletons.gui.game_control.IFunSubModesHolder (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__destroySubModes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getBattleSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__setDesiredSubMode (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invokeSubModesMethod (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invalidateSubModes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__onSubModeEvent (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubModesIDs (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubModes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubMode (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invokeSubModesEvent (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__createSubModes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventScope - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventScope - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventScope._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder - **IMPORTS** -> operator (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)