# fun_random.gui.feature.sub_systems.fun_sub_modes_info

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.sub_systems.fun_sub_modes_info
- **Objects:** 42
- **Updated:** 2026-12-02 10:59:26

## Objects

### fun_random.gui.feature.sub_systems.fun_sub_modes_info

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_info.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "FunSubModesInfo", 
    "FunSubModesState", 
    "FunSubModesStatus", 
    "IFunRandomController", 
    "PerformanceGroup", 
    "PeriodType", 
    "STATE_TO_SINGLE", 
    "_INNER_END_PERIODS", 
    "_NO_BATTLES_PERIODS", 
    "_OUTSIDE_PERIODS", 
    "absolute_import", 
    "chain", 
    "first", 
    "mergeIntervals", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "fini", 
    "getEventEndDate", 
    "getLeftTimeToPrimeTimesEnd", 
    "getPerformanceAlertGroup", 
    "getPrimeTimesForDay", 
    "getSubModesStatus", 
    "getTimeLeftUntilCycleSequenceFinish", 
    "isAvailable", 
    "isEntryPointAvailable"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubModesInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getEventEndDate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getPerformanceAlertGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getTimeLeftUntilCycleSequenceFinish

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BEFORE_STATES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "HIDDEN_ENTRY_STATES", 
    "HIDDEN_SELECTOR_STATES", 
    "INNER_STATES", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "SINGLE_FROZEN", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "endTime", 
    "primeDelta", 
    "rightBorder", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController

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

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.PerformanceGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.PeriodType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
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

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.PeriodType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.PeriodType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_sub_modes_info.mergeIntervals

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (allPrimeTimes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain.from_iterable (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.chain.next (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.PerformanceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo - **INHERITS** -> skeletons.gui.game_control.IFunSubModesInfo (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getPrimeTimesForDay (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getEventEndDate (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getTimeLeftUntilCycleSequenceFinish (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.FunSubModesInfo.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.PeriodType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_info.PeriodType - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_sub_modes_info.PeriodType._member_type_ (Runtime class dictionary)