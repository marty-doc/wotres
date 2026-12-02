# gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums
- **Objects:** 10
- **Updated:** 2026-12-02 11:09:01

## Objects

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/common/enums.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Enum", 
    "MissionCategory", 
    "OperationState", 
    "ParamTooltipType"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.MissionCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ASSAULT", 
    "SNIPER", 
    "SUPPORT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.MissionCategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.MissionCategory"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.OperationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE", 
    "AVAILABLE", 
    "COMPLETED", 
    "COMPLETED_WITH_HONORS", 
    "LOCKED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.OperationState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.OperationState"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.ParamTooltipType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CUSTOM_SIMPLE", 
    "PM3_POINTS", 
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.ParamTooltipType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.ParamTooltipType"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.OperationState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.OperationState - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.OperationState._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.ParamTooltipType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.ParamTooltipType - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.ParamTooltipType._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.MissionCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.MissionCategory - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.common.enums.MissionCategory._member_type_ (Runtime class dictionary)