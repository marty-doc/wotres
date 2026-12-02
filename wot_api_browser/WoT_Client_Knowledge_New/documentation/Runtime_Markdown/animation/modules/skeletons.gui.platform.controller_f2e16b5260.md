# skeletons.gui.platform.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.platform.controller
- **Objects:** 4
- **Updated:** 2026-12-02 11:22:47

## Objects

### skeletons.gui.platform.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/platform/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IPlatformRequestController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.controller.IPlatformRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.controller.IPlatformRequestController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.controller.IPlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.controller.IPlatformRequestController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.controller.IPlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- skeletons.gui.platform.controller.IPlatformRequestController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.platform.controller.IPlatformRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.controller.IPlatformRequestController.fini (Runtime class dictionary)
- skeletons.gui.platform.controller.IPlatformRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.controller.IPlatformRequestController.init (Runtime class dictionary)