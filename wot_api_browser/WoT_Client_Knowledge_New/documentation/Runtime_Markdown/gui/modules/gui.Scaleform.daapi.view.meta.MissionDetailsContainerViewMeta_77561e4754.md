# gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta
- **Objects:** 8
- **Updated:** 2026-12-02 11:02:59

## Objects

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/MissionDetailsContainerViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseMissionDetailsContainerViewMeta", 
    "MissionDetailsContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setInitDataS", 
    "as_setMissionDataS", 
    "closeView", 
    "requestMissionData"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.as_setMissionDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.requestMissionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onTokenBuyClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta.onTokenBuyClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId, questId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.requestMissionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.as_setMissionDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta.onTokenBuyClick (Runtime class dictionary)