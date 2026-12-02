# gui.Scaleform.framework.WaitingView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.WaitingView
- **Objects:** 21
- **Updated:** 2026-12-02 11:03:22

## Objects

### gui.Scaleform.framework.WaitingView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/WaitingView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IWaitingWidget", 
    "InputHandler", 
    "Keys", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "WaitingView", 
    "WaitingViewMeta", 
    "absolute_import", 
    "backport"
  ]
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cancelCallback", 
    "hideWaiting", 
    "setBackgroundImage", 
    "setCallback", 
    "showWaiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.IWaitingWidget"
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.IWaitingWidget"
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget.setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.IWaitingWidget"
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget.setCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.IWaitingWidget"
}

### gui.Scaleform.framework.WaitingView.IWaitingWidget.showWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.IWaitingWidget"
}

### gui.Scaleform.framework.WaitingView.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.framework.WaitingView.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.framework.WaitingView.WaitingView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "cancelCallback", 
    "destroy", 
    "handleKeyUpEvent", 
    "hideWaiting", 
    "setBackgroundImage", 
    "setCallback", 
    "showWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WaitingViewMeta.WaitingViewMeta", 
    "skeletons.gui.app_loader.IWaitingWidget"
  ]
}

### gui.Scaleform.framework.WaitingView.WaitingView.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView"
}

### gui.Scaleform.framework.WaitingView.WaitingView.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView"
}

### gui.Scaleform.framework.WaitingView.WaitingView.handleKeyUpEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView"
}

### gui.Scaleform.framework.WaitingView.WaitingView.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView"
}

### gui.Scaleform.framework.WaitingView.WaitingView.setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView"
}

### gui.Scaleform.framework.WaitingView.WaitingView.setCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView"
}

### gui.Scaleform.framework.WaitingView.WaitingView.showWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingView"
}

### gui.Scaleform.framework.WaitingView.WaitingViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_hideWaitingS", 
    "as_showBackgroundImgS", 
    "as_showWaitingS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_hideWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingViewMeta"
}

### gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_showBackgroundImgS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, img)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingViewMeta"
}

### gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_showWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, softStart, showBg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.WaitingView.WaitingViewMeta"
}

## Relationships

- gui.Scaleform.framework.WaitingView.WaitingViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.framework.WaitingView.WaitingViewMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_hideWaitingS (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingViewMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_showWaitingS (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingViewMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.WaitingViewMeta.as_showBackgroundImgS (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView - **IMPORTS** -> gui.InputHandler (Runtime module namespace reference)
- gui.Scaleform.framework.WaitingView.WaitingView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WaitingViewMeta.WaitingViewMeta (Runtime class __bases__)
- gui.Scaleform.framework.WaitingView.WaitingView - **INHERITS** -> skeletons.gui.app_loader.IWaitingWidget (Runtime class __bases__)
- gui.Scaleform.framework.WaitingView.WaitingView - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.WaitingView.cancelCallback (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.WaitingView.showWaiting (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.WaitingView.setBackgroundImage (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.WaitingView.handleKeyUpEvent (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.WaitingView.setCallback (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.WaitingView.destroy (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.WaitingView - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.WaitingView.hideWaiting (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.Scaleform.framework.WaitingView.IWaitingWidget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.WaitingView.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.IWaitingWidget.cancelCallback (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.IWaitingWidget.setCallback (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.IWaitingWidget.showWaiting (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.IWaitingWidget.setBackgroundImage (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.framework.WaitingView.IWaitingWidget.hideWaiting (Runtime class dictionary)
- gui.Scaleform.framework.WaitingView - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)