# gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers
- **Objects:** 29
- **Updated:** 2026-12-02 11:01:59

## Objects

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/forsell/forsell_cm_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CMLabel", 
    "ContextMenu", 
    "EVENT_BUS_SCOPE", 
    "EventSystemEntity", 
    "ForSellCMHandler", 
    "SequenceIDGenerator", 
    "absolute_import", 
    "events", 
    "option", 
    "shared_events", 
    "showSellDialog"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.CMLabel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_makeOption"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu._makeOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity.addRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity.removeRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ForSellCMHandler__sqGen", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "sell", 
    "showInfo", 
    "switchSaleOption"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler.switchSaleOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.option

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (order, label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.showSellDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler.switchSaleOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ForSellCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu._makeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.ContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.CMLabel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.forsell_cm_handlers - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)