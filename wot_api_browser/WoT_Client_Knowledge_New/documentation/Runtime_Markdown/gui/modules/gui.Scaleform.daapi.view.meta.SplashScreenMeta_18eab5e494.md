# gui.Scaleform.daapi.view.meta.SplashScreenMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.SplashScreenMeta
- **Objects:** 11
- **Updated:** 2026-12-02 11:03:11

## Objects

### gui.Scaleform.daapi.view.meta.SplashScreenMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/SplashScreenMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DAAPISimpleContainerMeta", 
    "SplashScreenMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_disposeS", 
    "as_populateS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
  ]
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta.as_disposeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta.as_populateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_fadeOutS", 
    "as_playVideoS", 
    "as_setSizeS", 
    "fadeOutComplete", 
    "onComplete", 
    "onError"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_fadeOutS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_playVideoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_setSizeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.fadeOutComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.onComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.onError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.onComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.fadeOutComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_fadeOutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.onError (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_playVideoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_setSizeS (Runtime class dictionary)