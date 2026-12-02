# gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta
- **Objects:** 11
- **Updated:** 2026-12-02 11:02:58

## Objects

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/MissionAwardWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AwardWindowBase", 
    "MissionAwardWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_AwardWindowBase__playSound", 
    "_dispose", 
    "_getTypeSpecificFields", 
    "_populate", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AwardWindowsBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._AwardWindowBase__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._getTypeSpecificFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setDataS", 
    "onCurrentQuestClick", 
    "onNextQuestClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.award_window_base.AwardWindowBase"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.onCurrentQuestClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.onNextQuestClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AwardWindowsBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._AwardWindowBase__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._getTypeSpecificFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.award_window_base.AwardWindowBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.onNextQuestClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.onCurrentQuestClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.as_setDataS (Runtime class dictionary)