# gui.Scaleform.framework.managers.context_menu

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.managers.context_menu
- **Objects:** 52
- **Updated:** 2026-12-02 11:03:29

## Objects

### gui.Scaleform.framework.managers.context_menu

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/managers/context_menu.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AbstractContextMenuCollectEventsHandler", 
    "AbstractContextMenuHandler", 
    "CM_BUY_COLOR", 
    "ContextMenuManager", 
    "ContextMenuManagerMeta", 
    "Event", 
    "EventManager", 
    "InputHandler", 
    "Keys", 
    "LOG_WARNING", 
    "SoftException", 
    "_SEPARATOR_ID", 
    "_getHandlerClass", 
    "_handlers", 
    "absolute_import", 
    "inspect", 
    "registerHandlers", 
    "unregisterHandlers", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getContexMenuHandler", 
    "onOptionSelect"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler._getContexMenuHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_AbstractContextMenuHandler__makeOptDataDefaults", 
    "_clearFlashValues", 
    "_dispatchChanges", 
    "_generateOptions", 
    "_initFlashValues", 
    "_makeItem", 
    "_makeSeparator", 
    "app", 
    "cmProxy", 
    "fini", 
    "getCMInfo", 
    "getOptions", 
    "makeItem", 
    "onOptionSelect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (optInitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._clearFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._dispatchChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._makeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._makeSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.cmProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.getCMInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.getOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.makeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.CM_BUY_COLOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13347959

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ContextMenuManager__disposeHandler", 
    "_ContextMenuManager__isMenuActive", 
    "_ContextMenuManager__onKeyDown", 
    "_dispose", 
    "_onOptionsChanged", 
    "_sendOptionsToFlash", 
    "getCurrentHandler", 
    "onHide", 
    "onOptionSelect", 
    "pyHide", 
    "requestOptions", 
    "show"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ContextMenuManagerMeta.ContextMenuManagerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__disposeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__isMenuActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__onKeyDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._onOptionsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._sendOptionsToFlash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.getCurrentHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.onHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.pyHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.requestOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handlerType, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_hideS", 
    "as_setOptionsS", 
    "as_showS", 
    "onHide", 
    "onOptionSelect", 
    "requestOptions"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_hideS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_setOptionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_showS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.onHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.requestOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.Scaleform.framework.managers.context_menu.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.context_menu.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Logging and Diagnostics

### gui.Scaleform.framework.managers.context_menu.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Logging and Diagnostics

### gui.Scaleform.framework.managers.context_menu._SEPARATOR_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

separate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.managers.context_menu._getHandlerClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handlerType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.registerHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*handlers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.framework.managers.context_menu.unregisterHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*handlerTypes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

## Relationships

- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler._getContexMenuHandler (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu - **IMPORTS** -> gui.InputHandler (Runtime module namespace reference)
- gui.Scaleform.framework.managers.context_menu - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ContextMenuManagerMeta.ContextMenuManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager.getCurrentHandler (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager.show (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager._onOptionsChanged (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager.onHide (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager.requestOptions (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager._sendOptionsToFlash (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__isMenuActive (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__onKeyDown (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__disposeHandler (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManager.pyHide (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu - **IMPORTS** -> inspect (Runtime module namespace reference)
- gui.Scaleform.framework.managers.context_menu - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.framework.managers.context_menu.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.EventManager - **DECLARES_PROPERTY** -> gui.Scaleform.framework.managers.context_menu.EventManager.hasAnyListener (Runtime property descriptor)
- gui.Scaleform.framework.managers.context_menu.EventManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.EventManager.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.EventManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.EventManager.register (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_setOptionsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.requestOptions (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.onHide (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_PROPERTY** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.app (Runtime property descriptor)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.fini (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.makeItem (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._makeSeparator (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.getOptions (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._dispatchChanges (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.getCMInfo (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_PROPERTY** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.cmProxy (Runtime property descriptor)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._makeItem (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.Event - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.context_menu.Event.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)