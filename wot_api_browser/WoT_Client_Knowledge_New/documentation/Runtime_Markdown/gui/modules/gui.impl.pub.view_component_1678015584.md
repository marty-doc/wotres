# gui.impl.pub.view_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.view_component
- **Objects:** 96
- **Updated:** 2026-12-02 11:14:17

## Objects

### gui.impl.pub.view_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/view_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ChildFlags", 
    "Event", 
    "EventManager", 
    "R", 
    "TViewModel", 
    "TYPE_CHECKING", 
    "ViewComponent", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "ViewStatus", 
    "_logger", 
    "absolute_import", 
    "iteritems", 
    "logging", 
    "weakref"
  ]
}

### gui.impl.pub.view_component.ChildFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "AUTO_DESTROY", 
    "EMPTY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.view_component.Event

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

### gui.impl.pub.view_component.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.Event"
}

### gui.impl.pub.view_component.EventManager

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

### gui.impl.pub.view_component.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.EventManager"
}

### gui.impl.pub.view_component.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_component.EventManager"
}

**Additional Topics:** Events and Handlers

### gui.impl.pub.view_component.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.EventManager"
}

### gui.impl.pub.view_component.R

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

**Additional Topics:** XML and Game Configuration

### gui.impl.pub.view_component.TViewModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.pub.view_component.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.impl.pub.view_component.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.pub.view_component.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewComponent"
}

### gui.impl.pub.view_component.ViewImpl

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

### gui.impl.pub.view_component.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewImpl"
}

### gui.impl.pub.view_component.ViewModel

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

### gui.impl.pub.view_component.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

**Additional Topics:** Entities and Components

### gui.impl.pub.view_component.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewModel"
}

### gui.impl.pub.view_component.ViewSettings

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

### gui.impl.pub.view_component.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_component.ViewSettings"
}

### gui.impl.pub.view_component.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.view_component.ViewSettings"
}

### gui.impl.pub.view_component.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.view_component.ViewSettings"
}

### gui.impl.pub.view_component.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.view_component.ViewSettings"
}

### gui.impl.pub.view_component.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_component.ViewSettings"
}

### gui.impl.pub.view_component.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.view_component.ViewSettings"
}

### gui.impl.pub.view_component.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.view_component._logger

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

### gui.impl.pub.view_component.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.pub.view_component.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.view_component - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.pub.view_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.view_component.ChildFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.view_component.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._setReal (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._getBool (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._getMap (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._getValue (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._setArray (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._setResource (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._getArray (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._setView (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel.rollback (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._getView (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._setMap (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._setString (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._getResource (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._getString (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel.hold (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._setBool (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel.transaction (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._setValue (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._initialize (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._getReal (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.pub.view_component.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewModel.commit (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.pub.view_component.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.pub.view_component.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.pub.view_component.ViewComponent - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.pub.view_component - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.impl.pub.view_component.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.view_component.EventManager - **DECLARES_PROPERTY** -> gui.impl.pub.view_component.EventManager.hasAnyListener (Runtime property descriptor)
- gui.impl.pub.view_component.EventManager - **DECLARES_METHOD** -> gui.impl.pub.view_component.EventManager.clear (Runtime class dictionary)
- gui.impl.pub.view_component.EventManager - **DECLARES_METHOD** -> gui.impl.pub.view_component.EventManager.register (Runtime class dictionary)
- gui.impl.pub.view_component.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.view_component.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.view_component.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.view_component.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.view_component.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.pub.view_component.ViewSettings - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewSettings.clear (Runtime class dictionary)
- gui.impl.pub.view_component.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.view_component.ViewSettings.flags (Runtime property descriptor)
- gui.impl.pub.view_component.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.view_component.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.pub.view_component.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.view_component.ViewSettings.model (Runtime property descriptor)
- gui.impl.pub.view_component.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.view_component.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.pub.view_component.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.pub.view_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_component.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.pub.view_component.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.pub.view_component.Event - **DECLARES_METHOD** -> gui.impl.pub.view_component.Event.clear (Runtime class dictionary)