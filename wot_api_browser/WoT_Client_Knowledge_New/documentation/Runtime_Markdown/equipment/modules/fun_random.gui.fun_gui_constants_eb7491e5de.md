# fun_random.gui.fun_gui_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.fun_gui_constants
- **Objects:** 28
- **Updated:** 2026-12-02 10:59:27

## Objects

### fun_random.gui.fun_gui_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/fun_gui_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ACCOUNT_SUBMODE_DEFAULT_SETTINGS", 
    "ATTR_NAME", 
    "AccountSettingsConstants", 
    "CONST_CONTAINER", 
    "ConstInjector", 
    "FUNCTIONAL_FLAG", 
    "FunRandomTooltipConstants", 
    "LUI_RULES", 
    "PRB_REQ_TYPE_ATTR_NAME", 
    "PREBATTLE_ACTION_NAME", 
    "REQUEST_TYPE", 
    "SCH_CLIENT_MSG_TYPE", 
    "SELECTOR_BATTLE_TYPES", 
    "VEHICLE_TAGS", 
    "Vehicle", 
    "_LUI_RULES", 
    "_LUI_RULE_ENTRY_POINT", 
    "_LUI_RULE_NOTIFICATIONS", 
    "absolute_import", 
    "initFunRandomLimitedUIIds", 
    "m_constants", 
    "settings"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.ATTR_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FUN_RANDOM

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.AccountSettingsConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM_ACCOUNT_SETTINGS", 
    "FUN_RANDOM_INFO_PAGE_SHOWN", 
    "FUN_RANDOM_SEEN_TRIGGERS_COMPLETION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_gui_constants.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.ConstInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.ConstInjector"
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.ConstInjector"
}

**Additional Topics:** User Interface, Localization and Text

### fun_random.gui.fun_gui_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.ConstInjector"
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.FunRandomTooltipConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FUN_RANDOM_CALENDAR_DAY", 
    "FUN_RANDOM_MODE_SELECTOR_CALENDAR_DAY", 
    "FUN_RANDOM_REWARDS", 
    "LOBBY_TOOLTIPS_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.PRB_REQ_TYPE_ATTR_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CHANGE_FUN_SUB_MODE

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.fun_gui_constants.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.fun_gui_constants.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CHANGE_FUN_SUB_MODE", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.REQUEST_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### fun_random.gui.fun_gui_constants.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### fun_random.gui.fun_gui_constants.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.fun_gui_constants.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.fun_gui_constants.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.shared.gui_items.Vehicle.VEHICLE_TAGS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.fun_gui_constants.VEHICLE_TAGS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_gui_constants.VEHICLE_TAGS"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.fun_gui_constants._LUI_RULE_ENTRY_POINT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FunRandomEntryPoint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### fun_random.gui.fun_gui_constants._LUI_RULE_NOTIFICATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FunRandomNotifications

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Social Features and Communication

### fun_random.gui.fun_gui_constants.initFunRandomLimitedUIIds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- fun_random.gui.fun_gui_constants - **IMPORTS** -> messenger.m_constants (Runtime module namespace reference)
- fun_random.gui.fun_gui_constants.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.VEHICLE_TAGS - **INHERITS** -> gui.shared.gui_items.Vehicle.VEHICLE_TAGS (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.VEHICLE_TAGS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.VEHICLE_TAGS - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.VEHICLE_TAGS._const_type (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.SCH_CLIENT_MSG_TYPE - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.SCH_CLIENT_MSG_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants - **IMPORTS** -> gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- fun_random.gui.fun_gui_constants.AccountSettingsConstants - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.FunRandomTooltipConstants - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- fun_random.gui.fun_gui_constants - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- fun_random.gui.fun_gui_constants.REQUEST_TYPE - **INHERITS** -> gui.prb_control.settings.REQUEST_TYPE (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.REQUEST_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.ConstInjector - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.ConstInjector._isEligible (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.ConstInjector - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.ConstInjector.inject (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.ConstInjector - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> fun_random.gui.fun_gui_constants.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)