# gui.impl.backport.backport_context_menu

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.backport.backport_context_menu
- **Objects:** 105
- **Updated:** 2026-12-02 11:06:04

## Objects

### gui.impl.backport.backport_context_menu

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/backport/backport_context_menu.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BackportContextMenuWindow", 
    "IAppLoader", 
    "Window", 
    "WindowFlags", 
    "WindowSettings", 
    "_ContextMenuData", 
    "_logger", 
    "absolute_import", 
    "createContextMenuData", 
    "dependency", 
    "logging", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.BackportContextMenuWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.BackportContextMenuWindow"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.backport.backport_context_menu.BackportContextMenuWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.BackportContextMenuWindow"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.BackportContextMenuWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.BackportContextMenuWindow"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.backport.backport_context_menu.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.backport.backport_context_menu.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._Window__attachToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._Window__attachToDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Python API and Object Model

### gui.impl.backport.backport_context_menu.Window._Window__detachFromContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._Window__detachFromDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Python API and Object Model

### gui.impl.backport.backport_context_menu.Window._Window__onContentStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._Window__onDecoratorStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Python API and Object Model

### gui.impl.backport.backport_context_menu.Window._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._cPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._cResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._cWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.backport.backport_context_menu.Window._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._getDecoratorViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

### gui.impl.backport.backport_context_menu.Window._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._onContentReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Python API and Object Model

### gui.impl.backport.backport_context_menu.Window._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Python API and Object Model

### gui.impl.backport.backport_context_menu.Window._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Python API and Object Model

### gui.impl.backport.backport_context_menu.Window.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.globalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.modalityFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.resetLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.setDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decorator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Python API and Object Model

### gui.impl.backport.backport_context_menu.Window.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.stateFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.tryFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.typeFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.Window.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.Window"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.backport.backport_context_menu.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.WindowSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_WindowSettings__proxy", 
    "areaID", 
    "clear", 
    "content", 
    "decorator", 
    "flags", 
    "layer", 
    "name", 
    "ownerViewID", 
    "parent", 
    "proxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.impl.backport.backport_context_menu.WindowSettings.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.impl.backport.backport_context_menu.WindowSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.impl.backport.backport_context_menu.WindowSettings.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.impl.backport.backport_context_menu.WindowSettings.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Python API and Object Model

### gui.impl.backport.backport_context_menu.WindowSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.impl.backport.backport_context_menu.WindowSettings.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.impl.backport.backport_context_menu.WindowSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.impl.backport.backport_context_menu.WindowSettings.ownerViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

### gui.impl.backport.backport_context_menu.WindowSettings.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.impl.backport.backport_context_menu.WindowSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.impl.backport.backport_context_menu._ContextMenuData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ContextMenuData(type, args)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu._ContextMenuData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu._ContextMenuData"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu._ContextMenuData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ContextMenuData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu._ContextMenuData"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu._ContextMenuData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ContextMenuData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_context_menu._ContextMenuData"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu._ContextMenuData.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu._ContextMenuData"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu._ContextMenuData.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_context_menu._ContextMenuData"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Logging and Diagnostics

### gui.impl.backport.backport_context_menu.createContextMenuData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_context_menu.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

## Relationships

- gui.impl.backport.backport_context_menu - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.backport.backport_context_menu.WindowSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_context_menu.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.WindowSettings.layer (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.WindowSettings.name (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.WindowSettings.parent (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.WindowSettings.clear (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.WindowSettings.ownerViewID (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.WindowSettings.content (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.WindowSettings.flags (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.WindowSettings.proxy (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.WindowSettings.decorator (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.WindowSettings.areaID (Runtime property descriptor)
- gui.impl.backport.backport_context_menu._ContextMenuData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.backport.backport_context_menu._ContextMenuData - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu._ContextMenuData._make (Runtime class dictionary)
- gui.impl.backport.backport_context_menu._ContextMenuData - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu._ContextMenuData.args (Runtime property descriptor)
- gui.impl.backport.backport_context_menu._ContextMenuData - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu._ContextMenuData._replace (Runtime class dictionary)
- gui.impl.backport.backport_context_menu._ContextMenuData - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu._ContextMenuData._asdict (Runtime class dictionary)
- gui.impl.backport.backport_context_menu._ContextMenuData - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu._ContextMenuData.type (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.backport.backport_context_menu - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.backport.backport_context_menu - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.backport.backport_context_menu.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.load (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.layer (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._cInit (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.uniqueID (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.show (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.tryFocus (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.typeFlag (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._cFini (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._onReady (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.showingStatus (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.setParent (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.resetLayer (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._onContentReady (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._cReady (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._onHidden (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.windowFlags (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.content (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.isReady (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._onShown (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.destroy (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.size (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.isHidden (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._onContentReleased (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._cResized (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._finalize (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.parent (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._onFocus (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.hide (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.canBeClosed (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.decorator (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.setContent (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.globalPosition (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.setDecorator (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.isModal (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._initialize (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.setLayer (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.reload (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.isFocused (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.stateFlag (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.modalityFlag (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.position (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window.getName (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_context_menu.Window.windowStatus (Runtime property descriptor)
- gui.impl.backport.backport_context_menu.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.backport.backport_context_menu.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.fini (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.init (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.backport.backport_context_menu.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_context_menu.IAppLoader.destroyBattle (Runtime class dictionary)