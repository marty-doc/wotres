# resource_well.gui.impl.gen.view_models.views.lobby.enums

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/resource_well.gui.impl.gen.view_models.views.lobby.enums
- **Objects:** 6
- **Updated:** 2026-12-02 11:22:36

## Objects

### resource_well.gui.impl.gen.view_models.views.lobby.enums

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/enums.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "Enum", 
    "EventMode"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum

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

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.gen.view_models.views.lobby.enums.EventMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### resource_well.gui.impl.gen.view_models.views.lobby.enums.EventMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.gen.view_models.views.lobby.enums.EventMode"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

## Relationships

- resource_well.gui.impl.gen.view_models.views.lobby.enums.EventMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.gui.impl.gen.view_models.views.lobby.enums.EventMode - **DECLARES_METHOD** -> resource_well.gui.impl.gen.view_models.views.lobby.enums.EventMode._member_type_ (Runtime class dictionary)
- resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum - **DECLARES_METHOD** -> resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum._member_type_ (Runtime class dictionary)
- resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum - **DECLARES_METHOD** -> resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum._convert (Runtime class dictionary)