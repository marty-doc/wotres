# resource_well.gui.shared.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.gui.shared.events
- **Objects:** 3
- **Updated:** 2026-12-02 11:22:39

## Objects

### resource_well.gui.shared.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/shared/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HasCtxEvent", 
    "ResourceWellLoadingViewEvent", 
    "absolute_import"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.events.HasCtxEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.events.ResourceWellLoadingViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DESTROY", 
    "LOAD"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration

## Relationships

- resource_well.gui.shared.events.ResourceWellLoadingViewEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- resource_well.gui.shared.events.HasCtxEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)