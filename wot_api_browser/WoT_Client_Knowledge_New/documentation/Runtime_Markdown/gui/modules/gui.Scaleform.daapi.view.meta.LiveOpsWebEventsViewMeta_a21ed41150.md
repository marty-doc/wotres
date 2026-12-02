# gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta
- **Objects:** 8
- **Updated:** 2026-12-02 11:02:56

## Objects

### gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/LiveOpsWebEventsViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LiveOpsWebEventsViewMeta", 
    "MissionsViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.LiveOpsWebEventsViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_hideDummyS", 
    "as_setBackgroundS", 
    "as_setWaitingVisibleS", 
    "as_showDummyS", 
    "dummyClicked"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta.as_hideDummyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta.as_setBackgroundS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta.as_setWaitingVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta.as_showDummyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta.dummyClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clickType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta.as_showDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta.as_hideDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta.as_setWaitingVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta.dummyClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.MissionsViewBaseMeta.as_setBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.LiveOpsWebEventsViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta (Runtime class __bases__)