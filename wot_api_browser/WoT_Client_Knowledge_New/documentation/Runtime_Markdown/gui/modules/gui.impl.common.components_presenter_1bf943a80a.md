# gui.impl.common.components_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.common.components_presenter
- **Objects:** 35
- **Updated:** 2026-12-02 11:06:10

## Objects

### gui.impl.common.components_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/common/components_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseSubModelView", 
    "BaseSubModelViewWithToolTips", 
    "ComponentsPresenterView", 
    "ViewImpl", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.components_presenter.BaseSubModelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

### gui.impl.common.components_presenter.BaseSubModelView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.BaseSubModelView"
}

### gui.impl.common.components_presenter.BaseSubModelView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.BaseSubModelView"
}

### gui.impl.common.components_presenter.BaseSubModelView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.BaseSubModelView"
}

### gui.impl.common.components_presenter.BaseSubModelView.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.BaseSubModelView"
}

### gui.impl.common.components_presenter.BaseSubModelView.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.BaseSubModelView"
}

### gui.impl.common.components_presenter.BaseSubModelView.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.BaseSubModelView"
}

### gui.impl.common.components_presenter.BaseSubModelView.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.BaseSubModelView"
}

### gui.impl.common.components_presenter.BaseSubModelViewWithToolTips

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.common.components_presenter.BaseSubModelViewWithToolTips.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.BaseSubModelViewWithToolTips"
}

### gui.impl.common.components_presenter.BaseSubModelViewWithToolTips.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.BaseSubModelViewWithToolTips"
}

### gui.impl.common.components_presenter.BaseSubModelViewWithToolTips.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.BaseSubModelViewWithToolTips"
}

### gui.impl.common.components_presenter.ComponentsPresenterView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_registerSubModels", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.common.components_presenter.ComponentsPresenterView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ComponentsPresenterView"
}

### gui.impl.common.components_presenter.ComponentsPresenterView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ComponentsPresenterView"
}

### gui.impl.common.components_presenter.ComponentsPresenterView._registerSubModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ComponentsPresenterView"
}

### gui.impl.common.components_presenter.ComponentsPresenterView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ComponentsPresenterView"
}

### gui.impl.common.components_presenter.ComponentsPresenterView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ComponentsPresenterView"
}

### gui.impl.common.components_presenter.ComponentsPresenterView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ComponentsPresenterView"
}

### gui.impl.common.components_presenter.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.common.components_presenter.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

### gui.impl.common.components_presenter.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.components_presenter.ViewImpl"
}

## Relationships

- gui.impl.common.components_presenter.ComponentsPresenterView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.common.components_presenter.ComponentsPresenterView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ComponentsPresenterView._finalize (Runtime class dictionary)
- gui.impl.common.components_presenter.ComponentsPresenterView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ComponentsPresenterView._onLoading (Runtime class dictionary)
- gui.impl.common.components_presenter.ComponentsPresenterView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ComponentsPresenterView.createToolTip (Runtime class dictionary)
- gui.impl.common.components_presenter.ComponentsPresenterView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ComponentsPresenterView.createToolTipContent (Runtime class dictionary)
- gui.impl.common.components_presenter.ComponentsPresenterView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ComponentsPresenterView.createPopOverContent (Runtime class dictionary)
- gui.impl.common.components_presenter.ComponentsPresenterView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ComponentsPresenterView._registerSubModels (Runtime class dictionary)
- gui.impl.common.components_presenter.BaseSubModelView - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.components_presenter.BaseSubModelView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.components_presenter.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.common.components_presenter.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.common.components_presenter.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.common.components_presenter.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.common.components_presenter.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.common.components_presenter.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.common.components_presenter.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.components_presenter.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.common.components_presenter.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.common.components_presenter.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.common.components_presenter.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.components_presenter.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.common.components_presenter.BaseSubModelViewWithToolTips - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.common.components_presenter.BaseSubModelViewWithToolTips - **DECLARES_METHOD** -> gui.impl.common.components_presenter.BaseSubModelViewWithToolTips.createToolTip (Runtime class dictionary)
- gui.impl.common.components_presenter.BaseSubModelViewWithToolTips - **DECLARES_METHOD** -> gui.impl.common.components_presenter.BaseSubModelViewWithToolTips.createToolTipContent (Runtime class dictionary)
- gui.impl.common.components_presenter.BaseSubModelViewWithToolTips - **DECLARES_METHOD** -> gui.impl.common.components_presenter.BaseSubModelViewWithToolTips.createPopOverContent (Runtime class dictionary)
- gui.impl.common.components_presenter - **IMPORTS** -> typing (Runtime module namespace reference)