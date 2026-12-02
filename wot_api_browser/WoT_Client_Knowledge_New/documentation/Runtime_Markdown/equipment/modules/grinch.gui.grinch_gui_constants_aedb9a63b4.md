# grinch.gui.grinch_gui_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.grinch_gui_constants
- **Objects:** 18
- **Updated:** 2026-12-02 11:00:25

## Objects

### grinch.gui.grinch_gui_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/grinch_gui_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ABILITY_COMMANDS", 
    "BATTLE_RESULTS_KEYS", 
    "BIG_PRESENT_CARRIER_ENTRY", 
    "CONDITION_ICON", 
    "CONTAINER_NAME", 
    "CommandMapping", 
    "ConstInjector", 
    "FUNCTIONAL_FLAG", 
    "GRINCH_LOCK_SOURCE_NAME", 
    "PREBATTLE_ACTION_NAME", 
    "SCH_CLIENT_MSG_TYPE", 
    "SELECTOR_BATTLE_TYPES", 
    "TRANSFORM_FLAG", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "cond_formatters", 
    "m_constants", 
    "settings", 
    "views"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.grinch_gui_constants.BIG_PRESENT_CARRIER_ENTRY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CONTAINER", 
    "SYMBOL", 
    "TRANSFORM_PROPS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.grinch_gui_constants.CONDITION_ICON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### grinch.gui.grinch_gui_constants.CONTAINER_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALIVE_VEHICLES", 
    "DEAD_VEHICLES", 
    "EQUIPMENTS", 
    "FLAGS", 
    "HQS", 
    "ICONS", 
    "PERSONAL", 
    "PROTECTION_ZONE", 
    "TEAM_POINTS", 
    "ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.grinch_gui_constants.ConstInjector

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

### grinch.gui.grinch_gui_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.grinch_gui_constants.ConstInjector"
}

**Additional Topics:** User Interface

### grinch.gui.grinch_gui_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.grinch_gui_constants.ConstInjector"
}

**Additional Topics:** User Interface, Localization and Text

### grinch.gui.grinch_gui_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.grinch_gui_constants.ConstInjector"
}

**Additional Topics:** User Interface

### grinch.gui.grinch_gui_constants.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.grinch_gui_constants.GRINCH_LOCK_SOURCE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinchNotificationLockSource

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### grinch.gui.grinch_gui_constants.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### grinch.gui.grinch_gui_constants.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.grinch_gui_constants.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, User Interface

### grinch.gui.grinch_gui_constants.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### grinch.gui.grinch_gui_constants.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### grinch.gui.grinch_gui_constants.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.grinch_gui_constants.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, User Interface

### grinch.gui.grinch_gui_constants.TRANSFORM_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT", 
    "FULL", 
    "NO_POSITION", 
    "NO_ROTATION", 
    "NO_SCALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.grinch_gui_constants.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.grinch_gui_constants.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.grinch_gui_constants.VIEW_ALIAS"
}

**Additional Topics:** User Interface

## Relationships

- grinch.gui.grinch_gui_constants - **IMPORTS** -> gui.server_events.cond_formatters (Runtime module namespace reference)
- grinch.gui.grinch_gui_constants - **IMPORTS** -> messenger.m_constants (Runtime module namespace reference)
- grinch.gui.grinch_gui_constants - **IMPORTS** -> gui.Scaleform.daapi.settings.views (Runtime module namespace reference)
- grinch.gui.grinch_gui_constants - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- grinch.gui.grinch_gui_constants.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> grinch.gui.grinch_gui_constants.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- grinch.gui.grinch_gui_constants.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> grinch.gui.grinch_gui_constants.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- grinch.gui.grinch_gui_constants.BIG_PRESENT_CARRIER_ENTRY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.ConstInjector - **DECLARES_METHOD** -> grinch.gui.grinch_gui_constants.ConstInjector._isEligible (Runtime class dictionary)
- grinch.gui.grinch_gui_constants.ConstInjector - **DECLARES_METHOD** -> grinch.gui.grinch_gui_constants.ConstInjector.inject (Runtime class dictionary)
- grinch.gui.grinch_gui_constants.ConstInjector - **DECLARES_METHOD** -> grinch.gui.grinch_gui_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- grinch.gui.grinch_gui_constants.SCH_CLIENT_MSG_TYPE - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.SCH_CLIENT_MSG_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.CONTAINER_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.VIEW_ALIAS - **DECLARES_METHOD** -> grinch.gui.grinch_gui_constants.VIEW_ALIAS._const_type (Runtime class dictionary)
- grinch.gui.grinch_gui_constants.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.grinch_gui_constants - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- grinch.gui.grinch_gui_constants.TRANSFORM_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)