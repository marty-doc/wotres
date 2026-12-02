# battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view
- **Objects:** 34
- **Updated:** 2026-12-02 10:57:42

## Objects

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/shop_button_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "R", 
    "ShopButtonTooltipView", 
    "ShopButtonTooltipViewModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "setEventInfo"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView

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
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "eventInfo", 
    "getEventInfoType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel.eventInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel.getEventInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.setEventInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Store and Purchases

## Relationships

- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags.getViewType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.model (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel._initialize (Runtime class dictionary)