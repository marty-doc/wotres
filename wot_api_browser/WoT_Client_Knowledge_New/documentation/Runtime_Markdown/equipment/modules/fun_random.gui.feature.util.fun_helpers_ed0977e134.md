# fun_random.gui.feature.util.fun_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.feature.util.fun_helpers
- **Objects:** 40
- **Updated:** 2026-12-02 10:59:27

## Objects

### fun_random.gui.feature.util.fun_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_COUNTER_ID", 
    "FEP_PROGRESSION_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_COUNTER_ID", 
    "FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IFunRandomController", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "_normalizeIntervals", 
    "absolute_import", 
    "canSelectFunRandomPrbEntity", 
    "dependency", 
    "getIdByTrigger", 
    "getProgressionInfoByExecutor", 
    "getProgressionNameByTrigger", 
    "getVehicleComparisonKey", 
    "isFunProgressionCounter", 
    "isFunProgressionTrigger", 
    "isFunProgressionUnlimitedTrigger", 
    "mergeIntervals", 
    "notifyCaller", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_alt_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_COUNTER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_counter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_alt_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_UNLIMITED_COUNTER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_counter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.IFunRandomController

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

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers._normalizeIntervals

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intervals)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.feature.util.fun_helpers.canSelectFunRandomPrbEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_helpers.getIdByTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (triggerQuestID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.feature.util.fun_helpers.getProgressionInfoByExecutor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (executorQuestID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.getProgressionNameByTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (triggerQuestID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.getVehicleComparisonKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.feature.util.fun_helpers.isFunProgressionCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.isFunProgressionTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.isFunProgressionUnlimitedTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_helpers.mergeIntervals

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (allPrimeTimes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.feature.util.fun_helpers.notifyCaller

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### fun_random.gui.feature.util.fun_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- fun_random.gui.feature.util.fun_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_helpers.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)