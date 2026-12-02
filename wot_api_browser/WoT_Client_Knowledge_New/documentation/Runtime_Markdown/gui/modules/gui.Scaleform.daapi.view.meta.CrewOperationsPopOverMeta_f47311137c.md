# gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta
- **Objects:** 6
- **Updated:** 2026-12-02 11:02:49

## Objects

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/CrewOperationsPopOverMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CrewOperationsPopOverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_updateS", 
    "invokeOperation", 
    "onToggleClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.as_updateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta"
}

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.invokeOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta"
}

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.onToggleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta"
}

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.SmartPopOverView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.invokeOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.onToggleClick (Runtime class dictionary)