# gui.Scaleform.daapi.view.meta.TrainingWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.TrainingWindowMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:03:15

## Objects

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/TrainingWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "TrainingWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "updateTrainingRoom"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, mapsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta"
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.updateTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, time, isPrivate, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.updateTrainingRoom (Runtime class dictionary)