# comp7_light.gui.impl.gen.view_models.views.lobby.enums

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/comp7_light.gui.impl.gen.view_models.views.lobby.enums
- **Objects:** 6
- **Updated:** 2026-12-02 10:58:38

## Objects

### comp7_light.gui.impl.gen.view_models.views.lobby.enums

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/enums.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "Enum", 
    "SeasonName"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum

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

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.gen.view_models.views.lobby.enums.SeasonName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### comp7_light.gui.impl.gen.view_models.views.lobby.enums.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.gen.view_models.views.lobby.enums.SeasonName"
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- comp7_light.gui.impl.gen.view_models.views.lobby.enums.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.gen.view_models.views.lobby.enums.SeasonName - **DECLARES_METHOD** -> comp7_light.gui.impl.gen.view_models.views.lobby.enums.SeasonName._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum - **DECLARES_METHOD** -> comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum - **DECLARES_METHOD** -> comp7_light.gui.impl.gen.view_models.views.lobby.enums.Enum._convert (Runtime class dictionary)