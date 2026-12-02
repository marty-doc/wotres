# gui.marathon

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.marathon
- **Objects:** 3
- **Updated:** 2026-12-02 11:14:35

## Objects

### gui.marathon

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/marathon/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ExampleMarathon", 
    "example_marathon", 
    "marathon_constants", 
    "marathon_event", 
    "marathon_event_container", 
    "marathon_event_controller", 
    "marathon_header_tooltips", 
    "marathon_resource_manager"
  ]
}

**Additional Topics:** User Interface

### gui.marathon.ExampleMarathon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_override"
  ], 
  "bases": [
    "gui.marathon.marathon_event_container.MarathonEventContainer"
  ]
}

**Additional Topics:** User Interface

### gui.marathon.ExampleMarathon._override

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.ExampleMarathon"
}

**Additional Topics:** User Interface

## Relationships

- gui.marathon - **IMPORTS** -> gui.marathon.marathon_constants (Runtime module namespace reference)
- gui.marathon - **IMPORTS** -> gui.marathon.marathon_event_controller (Runtime module namespace reference)
- gui.marathon - **IMPORTS** -> gui.marathon.marathon_event_container (Runtime module namespace reference)
- gui.marathon - **IMPORTS** -> gui.marathon.marathon_header_tooltips (Runtime module namespace reference)
- gui.marathon - **IMPORTS** -> gui.marathon.marathon_resource_manager (Runtime module namespace reference)
- gui.marathon.ExampleMarathon - **INHERITS** -> gui.marathon.marathon_event_container.MarathonEventContainer (Runtime class __bases__)
- gui.marathon.ExampleMarathon - **DECLARES_METHOD** -> gui.marathon.ExampleMarathon._override (Runtime class dictionary)
- gui.marathon - **IMPORTS** -> gui.marathon.marathon_event (Runtime module namespace reference)
- gui.marathon - **IMPORTS** -> gui.marathon.example_marathon (Runtime module namespace reference)