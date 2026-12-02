# battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants
- **Objects:** 7
- **Updated:** 2026-12-02 10:57:34

## Objects

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ConstInjector", 
    "QuestFlagTypes", 
    "absolute_import", 
    "flag_constants"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector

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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.QuestFlagTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes", 
    "constants_utils.ConstInjector"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.QuestFlagTypes._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.QuestFlagTypes"
}

## Relationships

- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector._isEligible (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector.inject (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.QuestFlagTypes - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.QuestFlagTypes - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.QuestFlagTypes - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants.QuestFlagTypes._const_type (Runtime class dictionary)