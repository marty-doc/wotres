# gui.impl.backport.backport_pop_over

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.backport.backport_pop_over
- **Objects:** 83
- **Updated:** 2026-12-02 11:06:04

## Objects

### gui.impl.backport.backport_pop_over

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/backport/backport_pop_over.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BackportPopOverContent", 
    "HidePopoverEvent", 
    "IAppLoader", 
    "PopOverViewImpl", 
    "R", 
    "ViewModel", 
    "ViewSettings", 
    "_PopOverData", 
    "_logger", 
    "absolute_import", 
    "createPopOverData", 
    "dependency", 
    "g_eventBus", 
    "logging", 
    "namedtuple"
  ]
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over.BackportPopOverContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BackportPopOverContent__appLoader", 
    "_BackportPopOverContent__onPopOverDestroy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.BackportPopOverContent"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.impl.backport.backport_pop_over.BackportPopOverContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.BackportPopOverContent"
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over.BackportPopOverContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.BackportPopOverContent"
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over.HidePopoverEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HIDE_POPOVER", 
    "POPOVER_DESTROYED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader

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

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.impl.backport.backport_pop_over.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface

### gui.impl.backport.backport_pop_over.PopOverViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over.PopOverViewImpl.isCloseBtnVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_pop_over.PopOverViewImpl"
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.backport.backport_pop_over.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.impl.backport.backport_pop_over.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration

### gui.impl.backport.backport_pop_over.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration

### gui.impl.backport.backport_pop_over.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration

### gui.impl.backport.backport_pop_over.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.backport.backport_pop_over.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Store and Purchases

### gui.impl.backport.backport_pop_over.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_pop_over.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_pop_over.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_pop_over.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_pop_over.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_pop_over.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_pop_over.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_pop_over._PopOverData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PopOverData(alias, args)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "args"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over._PopOverData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over._PopOverData"
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over._PopOverData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PopOverData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over._PopOverData"
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over._PopOverData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PopOverData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_pop_over._PopOverData"
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over._PopOverData.alias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_pop_over._PopOverData"
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over._PopOverData.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_pop_over._PopOverData"
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.backport.backport_pop_over.createPopOverData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_pop_over.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.backport.backport_pop_over - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.backport.backport_pop_over.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._setReal (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._getBool (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._getMap (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._getValue (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._setArray (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._setResource (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._getArray (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._setView (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel.rollback (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._getView (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._setMap (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._setString (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._getResource (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._getString (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel.hold (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._setBool (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel.transaction (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._setValue (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._initialize (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._getReal (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewModel.commit (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.BackportPopOverContent - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.backport.backport_pop_over.BackportPopOverContent - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.BackportPopOverContent._finalize (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.BackportPopOverContent - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.BackportPopOverContent - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.BackportPopOverContent._initialize (Runtime class dictionary)
- gui.impl.backport.backport_pop_over - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.backport.backport_pop_over - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.backport.backport_pop_over.PopOverViewImpl - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.backport.backport_pop_over.PopOverViewImpl - **DECLARES_PROPERTY** -> gui.impl.backport.backport_pop_over.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.backport.backport_pop_over.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.fini (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.init (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.backport.backport_pop_over.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_pop_over.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.backport.backport_pop_over.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_pop_over.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.backport.backport_pop_over.ViewSettings - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over.ViewSettings.clear (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_pop_over.ViewSettings.flags (Runtime property descriptor)
- gui.impl.backport.backport_pop_over.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_pop_over.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.backport.backport_pop_over.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_pop_over.ViewSettings.model (Runtime property descriptor)
- gui.impl.backport.backport_pop_over._PopOverData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.backport.backport_pop_over._PopOverData - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over._PopOverData._replace (Runtime class dictionary)
- gui.impl.backport.backport_pop_over._PopOverData - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over._PopOverData._make (Runtime class dictionary)
- gui.impl.backport.backport_pop_over._PopOverData - **DECLARES_PROPERTY** -> gui.impl.backport.backport_pop_over._PopOverData.args (Runtime property descriptor)
- gui.impl.backport.backport_pop_over._PopOverData - **DECLARES_PROPERTY** -> gui.impl.backport.backport_pop_over._PopOverData.alias (Runtime property descriptor)
- gui.impl.backport.backport_pop_over._PopOverData - **DECLARES_METHOD** -> gui.impl.backport.backport_pop_over._PopOverData._asdict (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.HidePopoverEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)