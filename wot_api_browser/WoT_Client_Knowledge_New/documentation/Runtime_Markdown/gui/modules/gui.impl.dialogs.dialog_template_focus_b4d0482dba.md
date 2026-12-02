# gui.impl.dialogs.dialog_template_focus

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.dialog_template_focus
- **Objects:** 37
- **Updated:** 2026-12-02 11:06:13

## Objects

### gui.impl.dialogs.dialog_template_focus

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/dialog_template_focus.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseFocusPresenter", 
    "ButtonFocusingHandler", 
    "DialogBaseFocusViewModel", 
    "DialogFocusViewModel", 
    "DialogTemplateFocusingSystem", 
    "ViewImpl", 
    "absolute_import", 
    "clampFocusIndex", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "focusElementCount", 
    "updateFocusIndex"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter.updateFocusIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ButtonFocusingHandler__dialogTemplateViewModel", 
    "dispose", 
    "focusElementCount", 
    "updateFocusIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.focusElementCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.updateFocusIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getFocusedIndex", 
    "setFocusedIndex"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel"
}

### gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel.getFocusedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel"
}

### gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel.setFocusedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel"
}

### gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT_FOCUSED_INDEX", 
    "NOT_FOCUSED_INDEX", 
    "_initialize", 
    "onTabPressed"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.dialog_base_focus_view_model.DialogBaseFocusViewModel"
  ]
}

### gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel"
}

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_DialogTemplateFocusingSystem__buttonFocusing", 
    "_DialogTemplateFocusingSystem__currentFocusIndex", 
    "_DialogTemplateFocusingSystem__dialogTemplateViewModel", 
    "_DialogTemplateFocusingSystem__indexShifting", 
    "_DialogTemplateFocusingSystem__isStarted", 
    "_DialogTemplateFocusingSystem__maxIndex", 
    "_DialogTemplateFocusingSystem__next", 
    "_DialogTemplateFocusingSystem__presenters", 
    "_DialogTemplateFocusingSystem__setFocus", 
    "_DialogTemplateFocusingSystem__tabPressHandler", 
    "addFocusPresenter", 
    "dispose", 
    "setFocusingIndex", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backwards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__setFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presenter, globalIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__tabPressHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.addFocusPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presenter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.setFocusingIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.dialogs.dialog_template_focus.ViewImpl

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

### gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl"
}

### gui.impl.dialogs.dialog_template_focus.clampFocusIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, topLimit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.focusElementCount (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.updateFocusIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.dispose (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel.getFocusedIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel.setFocusedIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__setFocus (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.setFocusingIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.addFocusPresenter (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.dispose (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__tabPressHandler (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.start (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__next (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel - **INHERITS** -> gui.impl.gen.view_models.views.dialogs.dialog_base_focus_view_model.DialogBaseFocusViewModel (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter.updateFocusIndex (Runtime class dictionary)