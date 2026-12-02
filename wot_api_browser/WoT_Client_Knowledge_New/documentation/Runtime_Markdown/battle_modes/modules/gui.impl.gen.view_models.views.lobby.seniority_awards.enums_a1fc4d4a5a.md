# gui.impl.gen.view_models.views.lobby.seniority_awards.enums

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.seniority_awards.enums
- **Objects:** 6
- **Updated:** 2026-12-02 11:09:25

## Objects

### gui.impl.gen.view_models.views.lobby.seniority_awards.enums

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/enums.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "Enum", 
    "ShopOnOpenState"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.seniority_awards.enums.Enum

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

### gui.impl.gen.view_models.views.lobby.seniority_awards.enums.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.seniority_awards.enums.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.seniority_awards.enums.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.seniority_awards.enums.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.seniority_awards.enums.ShopOnOpenState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AVAILABLE", 
    "DISABLED", 
    "NOT_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### gui.impl.gen.view_models.views.lobby.seniority_awards.enums.ShopOnOpenState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.seniority_awards.enums.ShopOnOpenState"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

## Relationships

- gui.impl.gen.view_models.views.lobby.seniority_awards.enums.ShopOnOpenState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.seniority_awards.enums.ShopOnOpenState - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.seniority_awards.enums.ShopOnOpenState._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.seniority_awards.enums.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.seniority_awards.enums.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.seniority_awards.enums.Enum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.seniority_awards.enums.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.seniority_awards.enums.Enum._convert (Runtime class dictionary)