# fun_random.gui.feature.models.notifications

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.models.notifications
- **Objects:** 31
- **Updated:** 2026-12-02 10:59:24

## Objects

### fun_random.gui.feature.models.notifications

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/models/notifications.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "FUN_RANDOM_NOTIFICATIONS_FROZEN", 
    "FUN_RANDOM_NOTIFICATIONS_PROGRESSIONS", 
    "FUN_RANDOM_NOTIFICATIONS_SUB_MODES", 
    "FunNewProgressionNotification", 
    "FunNewSubModesNotification", 
    "FunNotification", 
    "FunNotificationCtx", 
    "FunNotificationSubModeState", 
    "FunNotificationType", 
    "FunStopSubModesNotification", 
    "FunSwitchOffSubModesNotification", 
    "FunSwitchOnSubModesNotification", 
    "ReprInjector", 
    "absolute_import", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FUN_RANDOM_NOTIFICATIONS_FROZEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomNotificationsFrozen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FUN_RANDOM_NOTIFICATIONS_PROGRESSIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomNotificationsProgressions

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.models.notifications.FUN_RANDOM_NOTIFICATIONS_SUB_MODES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomNotificationsSubModes

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNewProgressionNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildNotifications"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNewProgressionNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNewProgressionNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNewSubModesNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_NEW_NOTIFICATION", 
    "_NEW_STATES", 
    "_PROGRESSION_NOTIFICATION", 
    "aggregateNotifications", 
    "buildNotifications", 
    "isNewProgression", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNewSubModesNotification.aggregateNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, notifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNewSubModesNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNewSubModesNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNewSubModesNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_getSettingsKeys", 
    "_isNewProgression", 
    "_markProgressionAsSeen", 
    "aggregateNotifications", 
    "buildNotifications", 
    "notificationType", 
    "updateStoredSubModes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNotification._getSettingsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModes, subModesIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNotification._isNewProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNotification._markProgressionAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progression, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNotification.aggregateNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, notifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNotification.updateStoredSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### fun_random.gui.feature.models.notifications.FunNotificationCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "isInFunRandom", 
    "newStates", 
    "progression", 
    "settings", 
    "subModes", 
    "transactions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNotificationSubModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNotificationSubModeState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunNotificationSubModeState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunNotificationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "NEW_PROGRESSION", 
    "NEW_SUB_MODES", 
    "STOP_ALL_SUB_MODES", 
    "STOP_SUB_MODES", 
    "SWITCH_OFF_SUB_MODES", 
    "SWITCH_ON_SUB_MODES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunStopSubModesNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FINISH_STATES", 
    "_PROGRESSION_NOTIFICATION", 
    "_STOP_NOTIFICATIONS", 
    "aggregateNotifications", 
    "buildNotifications", 
    "isNewProgression", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunStopSubModesNotification.aggregateNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, notifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunStopSubModesNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunStopSubModesNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunStopSubModesNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AVAILABLE_STATE", 
    "_FROZEN_STATE", 
    "buildNotifications", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AVAILABLE_STATE", 
    "buildNotifications", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.notifications.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.feature.models.notifications.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

## Relationships

- fun_random.gui.feature.models.notifications.FunNewProgressionNotification - **INHERITS** -> fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunNewProgressionNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunNewProgressionNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunNotification.updateStoredSubModes (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunNotification._markProgressionAsSeen (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunNotification._getSettingsKeys (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunNotification._isNewProgression (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification - **INHERITS** -> fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunSwitchOffSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotificationCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.ReprInjector - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.ReprInjector.simple (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.ReprInjector - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.ReprInjector.withParent (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNotificationSubModeState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunNotificationSubModeState - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunNotificationSubModeState._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification - **INHERITS** -> fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunSwitchOnSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunStopSubModesNotification - **INHERITS** -> fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunStopSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunStopSubModesNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunStopSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunStopSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNewSubModesNotification - **INHERITS** -> fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.models.notifications.FunNewSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunNewSubModesNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications.FunNewSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.models.notifications.FunNewSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.models.notifications - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.models.notifications.FunNotificationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)