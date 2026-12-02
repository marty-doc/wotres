# uilogging.seniority_awards.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.seniority_awards.loggers
- **Objects:** 32
- **Updated:** 2026-12-02 11:23:16

## Objects

### uilogging.seniority_awards.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/seniority_awards/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CoinsNotificationLogger", 
    "LogLevels", 
    "MetricsLogger", 
    "RewardNotificationLogger", 
    "SeniorityAwardsFeatures", 
    "SeniorityAwardsLogActions", 
    "SeniorityAwardsLogButtons", 
    "SeniorityAwardsLogKeys", 
    "SeniorityAwardsLogSpaces", 
    "SeniorityAwardsMetricsLogger", 
    "TYPE_CHECKING", 
    "VehicleSelectionErrorNotificationsLogger", 
    "VehicleSelectionNotificationLogger", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "noexcept"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.CoinsNotificationLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### uilogging.seniority_awards.loggers.CoinsNotificationLogger.handleClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.CoinsNotificationLogger"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### uilogging.seniority_awards.loggers.CoinsNotificationLogger.handleDisplayedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.CoinsNotificationLogger"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### uilogging.seniority_awards.loggers.LogLevels

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEBUG", 
    "INFO", 
    "NOTSET", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.seniority_awards.loggers.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.MetricsLogger"
}

### uilogging.seniority_awards.loggers.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.seniority_awards.loggers.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.seniority_awards.loggers.RewardNotificationLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### uilogging.seniority_awards.loggers.RewardNotificationLogger.handleClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.RewardNotificationLogger"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### uilogging.seniority_awards.loggers.RewardNotificationLogger.handleDisplayedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.RewardNotificationLogger"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### uilogging.seniority_awards.loggers.SeniorityAwardsFeatures

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FEATURE", 
    "VEHICLE_SELECTION_FEATURE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.SeniorityAwardsFeatures._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.SeniorityAwardsFeatures"
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.SeniorityAwardsLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "DISPLAYED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.SeniorityAwardsLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.SeniorityAwardsLogActions"
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.SeniorityAwardsLogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CLAIM_BUTTON", 
    "SELECT_BUTTON", 
    "SHOP_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.SeniorityAwardsLogButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.SeniorityAwardsLogButtons"
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.SeniorityAwardsLogKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "COINS_NOTIFICATION", 
    "MULTIPLE_TOKENS_NOTIFICATION_ERROR", 
    "REWARD_NOTIFICATION", 
    "TIMEOUT_NOTIFICATION_ERROR", 
    "VEHICLE_SELECTION_NOTIFICATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.SeniorityAwardsLogKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.SeniorityAwardsLogKeys"
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.SeniorityAwardsLogSpaces

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HANGAR", 
    "NOTIFICATION_CENTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.SeniorityAwardsLogSpaces._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.SeniorityAwardsLogSpaces"
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.seniority_awards.loggers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "handleMultipleTokensError", 
    "handleTimeoutError"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger.handleMultipleTokensError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger.handleTimeoutError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Timers and Scheduling, Vehicles

### uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger.handleClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger.handleDisplayedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### uilogging.seniority_awards.loggers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.seniority_awards.loggers.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger.handleTimeoutError (Runtime class dictionary)
- uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger.handleMultipleTokensError (Runtime class dictionary)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogButtons - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogButtons - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.SeniorityAwardsLogButtons._member_type_ (Runtime class dictionary)
- uilogging.seniority_awards.loggers - **IMPORTS** -> logging (Runtime module namespace reference)
- uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers.RewardNotificationLogger - **INHERITS** -> uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers.RewardNotificationLogger - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.RewardNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.RewardNotificationLogger - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.RewardNotificationLogger.handleClickAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.seniority_awards.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.seniority_awards.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.SeniorityAwardsFeatures - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsFeatures - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsFeatures - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.SeniorityAwardsFeatures._member_type_ (Runtime class dictionary)
- uilogging.seniority_awards.loggers.CoinsNotificationLogger - **INHERITS** -> uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers.CoinsNotificationLogger - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.CoinsNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.CoinsNotificationLogger - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.CoinsNotificationLogger.handleClickAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogKeys - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogKeys - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.SeniorityAwardsLogKeys._member_type_ (Runtime class dictionary)
- uilogging.seniority_awards.loggers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogSpaces - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogSpaces - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogSpaces - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.SeniorityAwardsLogSpaces._member_type_ (Runtime class dictionary)
- uilogging.seniority_awards.loggers.LogLevels - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogActions - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.SeniorityAwardsLogActions._member_type_ (Runtime class dictionary)
- uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger - **INHERITS** -> uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger - **DECLARES_METHOD** -> uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger.handleClickAction (Runtime class dictionary)