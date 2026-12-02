# gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta
- **Objects:** 11
- **Updated:** 2026-12-02 11:02:59

## Objects

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/MissionsListViewBaseMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MissionsListViewBaseMeta", 
    "MissionsViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_getDPS", 
    "as_scrollToItemS", 
    "openMissionDetailsView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.as_getDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.as_scrollToItemS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idFieldName, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.openMissionDetailsView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, blockId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta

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

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_hideDummyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_setBackgroundS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_setWaitingVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_showDummyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.dummyClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clickType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_showDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_hideDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_setWaitingVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.dummyClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_setBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.openMissionDetailsView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.as_scrollToItemS (Runtime class dictionary)