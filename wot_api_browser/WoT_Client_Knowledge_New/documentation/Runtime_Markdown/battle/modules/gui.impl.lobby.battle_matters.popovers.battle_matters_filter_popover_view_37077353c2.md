# gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view
- **Objects:** 38
- **Updated:** 2026-12-02 11:10:35

## Objects

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleMattersFilterPopoverView", 
    "BattleMattersFilterPopoverViewModel", 
    "FilterControlViewModel", 
    "PopOverViewImpl", 
    "R", 
    "ViewFlags", 
    "ViewSettings", 
    "absolute_import", 
    "iteritems"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_BattleMattersFilterPopoverView__filters", 
    "_BattleMattersFilterPopoverView__updateCallback", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_changeVMValue", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "_updateFilter", 
    "onToggleFilter", 
    "updateFilterFromOutside", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._changeVMValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, valuesDict, valueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._updateFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.onToggleFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.updateFilterFromOutside

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARG_CONTROL_NATION", 
    "ARG_CONTROL_TYPE", 
    "_initialize", 
    "getNations", 
    "getNationsType", 
    "getTypes", 
    "getTypesType", 
    "onToggleFilter", 
    "setNations", 
    "setTypes"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getNationsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getTypesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.setNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.setTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsSelected", 
    "getName", 
    "setIsSelected", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.getIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.setIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl.isCloseBtnVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings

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

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.setNations (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getTypesType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getNationsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getNations (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.setTypes (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getTypes (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.setName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.getName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.onToggleFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._updateFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.updateFilterFromOutside (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._changeVMValue (Runtime class dictionary)