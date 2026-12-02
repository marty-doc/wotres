# gui.impl.backport.backport_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.backport.backport_tooltip
- **Objects:** 177
- **Updated:** 2026-12-02 11:06:05

## Objects

### gui.impl.backport.backport_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/backport/backport_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "DecoratedTooltipWindow", 
    "IAppLoader", 
    "PositionAnchor", 
    "R", 
    "TYPE_CHECKING", 
    "TooltipData", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "Window", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowView", 
    "_BackportTooltipContent", 
    "_STATE_TYPE_INFO", 
    "absolute_import", 
    "createAndLoadBackportTooltipWindow", 
    "createBackportTooltipContent", 
    "createTooltipData", 
    "dependency", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.DecoratedTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.DecoratedTooltipWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.DecoratedTooltipWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.DecoratedTooltipWindow.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.DecoratedTooltipWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.backport.backport_tooltip.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.backport.backport_tooltip.PositionAnchor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BOTTOM", 
    "LEFT", 
    "RIGHT", 
    "TOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.backport.backport_tooltip.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.backport.backport_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.backport.backport_tooltip.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.backport.backport_tooltip.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.backport.backport_tooltip.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.backport.backport_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.backport.backport_tooltip.Window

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

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._Window__attachToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._Window__attachToDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.backport.backport_tooltip.Window._Window__detachFromContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._Window__detachFromDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.backport.backport_tooltip.Window._Window__onContentStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._Window__onDecoratorStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.backport.backport_tooltip.Window._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._cPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._cResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._cWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.backport.backport_tooltip.Window._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._getDecoratorViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._onContentReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.backport.backport_tooltip.Window._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.backport.backport_tooltip.Window._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.backport.backport_tooltip.Window.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.globalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.modalityFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.resetLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.setDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decorator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.backport.backport_tooltip.Window.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.stateFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.tryFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.typeFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.Window.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.backport.backport_tooltip.WindowFlags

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

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.backport.backport_tooltip.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.backport.backport_tooltip.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.backport.backport_tooltip.WindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.backport.backport_tooltip.WindowView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.WindowView"
}

### gui.impl.backport.backport_tooltip._BackportTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BackportTooltipContent__mousePosX", 
    "_BackportTooltipContent__mousePosY", 
    "_BackportTooltipContent__tooltipData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onHidden", 
    "_onShown", 
    "appLoader"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip._BackportTooltipContent._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip._BackportTooltipContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip._BackportTooltipContent._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.backport.backport_tooltip._BackportTooltipContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip._STATE_TYPE_INFO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

INFO

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.createAndLoadBackportTooltipWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.createBackportTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.backport.backport_tooltip.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.backport.backport_tooltip._BackportTooltipContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.backport.backport_tooltip._BackportTooltipContent - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip._BackportTooltipContent._onHidden (Runtime class dictionary)
- gui.impl.backport.backport_tooltip._BackportTooltipContent - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip._BackportTooltipContent._onShown (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.load (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.layer (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._cInit (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.uniqueID (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.show (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.tryFocus (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.typeFlag (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._cFini (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._onReady (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.showingStatus (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.setParent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.resetLayer (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._onContentReady (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._cReady (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._onHidden (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.windowFlags (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.content (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.isReady (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._onShown (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.destroy (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.size (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.isHidden (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._onContentReleased (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._cResized (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._finalize (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.parent (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._onFocus (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.hide (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.canBeClosed (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.decorator (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.setContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.globalPosition (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.setDecorator (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.isModal (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._initialize (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.setLayer (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.reload (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.isFocused (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.stateFlag (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.modalityFlag (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.position (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window.getName (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.Window.windowStatus (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.WindowImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.WindowImpl.center (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.WindowImpl.area (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.WindowImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.WindowImpl.move (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.WindowImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.fini (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.init (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowView - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.WindowView - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.WindowView.viewModel (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.PositionAnchor - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.TooltipData - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.TooltipData._make (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.TooltipData - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.TooltipData - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.TooltipData._asdict (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.TooltipData - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.TooltipData - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.TooltipData._replace (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.TooltipData - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.TooltipData - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.TooltipData - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._setReal (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._getBool (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._getMap (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._getValue (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._setArray (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._setResource (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._getArray (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._setView (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel.rollback (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._getView (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._setMap (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._setString (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._getResource (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._getString (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel.hold (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._setBool (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel.transaction (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._setValue (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._initialize (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._getReal (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewModel.commit (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.backport.backport_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.backport.backport_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.backport.backport_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.DecoratedTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.DecoratedTooltipWindow.move (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.impl.backport.backport_tooltip.DecoratedTooltipWindow._onReady (Runtime class dictionary)