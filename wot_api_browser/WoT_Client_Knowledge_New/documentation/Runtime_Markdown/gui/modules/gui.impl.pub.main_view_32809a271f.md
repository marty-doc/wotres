# gui.impl.pub.main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.main_view
- **Objects:** 64
- **Updated:** 2026-12-02 11:14:15

## Objects

### gui.impl.pub.main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MainView", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.MainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewImpl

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

### gui.impl.pub.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.main_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.main_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.main_view.ViewModel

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

### gui.impl.pub.main_view.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.pub.main_view.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.pub.main_view.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.pub.main_view.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.main_view.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.pub.main_view.ViewSettings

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

### gui.impl.pub.main_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.main_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.main_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.main_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.main_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.main_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.pub.main_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.main_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.main_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.pub.main_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.pub.main_view.MainView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.main_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.main_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.pub.main_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.pub.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.main_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.pub.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.main_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.pub.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.main_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.pub.main_view.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._setReal (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._getBool (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._getMap (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._getValue (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._setArray (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._setResource (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._getArray (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._setView (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel.rollback (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._getView (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._setMap (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._setString (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._getResource (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._getString (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel.hold (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._setBool (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel.transaction (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._setValue (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._initialize (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._getReal (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.main_view.ViewModel.commit (Runtime class dictionary)