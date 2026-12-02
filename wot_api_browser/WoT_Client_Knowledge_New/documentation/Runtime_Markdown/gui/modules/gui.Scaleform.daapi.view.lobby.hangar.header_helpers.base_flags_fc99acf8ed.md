# gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags
- **Objects:** 11
- **Updated:** 2026-12-02 11:01:29

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/base_flags.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Dict", 
    "IQuestsFlag", 
    "List", 
    "Optional", 
    "Union", 
    "absolute_import", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Dict"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "formatQuests", 
    "isFlagSuitable", 
    "showQuestsInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.isFlagSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.List"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.isFlagSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.List - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.List._gorg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Dict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Dict._gorg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags - **IMPORTS** -> typing (Runtime module namespace reference)