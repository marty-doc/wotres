# grinch.gui.prb_control.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.prb_control.settings
- **Objects:** 7
- **Updated:** 2026-12-02 11:00:31

## Objects

### grinch.gui.prb_control.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/prb_control/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ConstInjector", 
    "GRINCH_UNIT_RESTRICTION", 
    "UNIT_RESTRICTION", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.prb_control.settings.ConstInjector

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.prb_control.settings.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.settings.ConstInjector"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.prb_control.settings.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.settings.ConstInjector"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration, XML and Game Configuration

### grinch.gui.prb_control.settings.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.settings.ConstInjector"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.prb_control.settings.GRINCH_UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ROLE_FULL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.UNIT_RESTRICTION", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.prb_control.settings.UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- grinch.gui.prb_control.settings.GRINCH_UNIT_RESTRICTION - **INHERITS** -> gui.prb_control.settings.UNIT_RESTRICTION (Runtime class __bases__)
- grinch.gui.prb_control.settings.GRINCH_UNIT_RESTRICTION - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.settings.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.settings.ConstInjector - **DECLARES_METHOD** -> grinch.gui.prb_control.settings.ConstInjector._isEligible (Runtime class dictionary)
- grinch.gui.prb_control.settings.ConstInjector - **DECLARES_METHOD** -> grinch.gui.prb_control.settings.ConstInjector.inject (Runtime class dictionary)
- grinch.gui.prb_control.settings.ConstInjector - **DECLARES_METHOD** -> grinch.gui.prb_control.settings.ConstInjector.getExtraAttrs (Runtime class dictionary)
- grinch.gui.prb_control.settings.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)