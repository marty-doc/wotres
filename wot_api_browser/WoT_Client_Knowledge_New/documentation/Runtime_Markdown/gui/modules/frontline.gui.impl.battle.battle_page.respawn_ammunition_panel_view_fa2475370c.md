# frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view
- **Objects:** 54
- **Updated:** 2026-12-02 10:59:09

## Objects

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Event", 
    "EventManager", 
    "FLRespawnAmmunitionPanel", 
    "GROUPS_MAP", 
    "R", 
    "RespawnAmmunitionPanelView", 
    "RespawnAmmunitionPanelViewModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "showIngameMenu", 
    "typing"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event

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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager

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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager"
}

**Additional Topics:** Events and Handlers

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel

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
    "_createAmmunitionGroupsController"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.R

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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_RespawnAmmunitionPanelView__addListeners", 
    "_RespawnAmmunitionPanelView__ammunitionPanel", 
    "_RespawnAmmunitionPanelView__changeSetup", 
    "_RespawnAmmunitionPanelView__eventManager", 
    "_RespawnAmmunitionPanelView__onChangeSetupByButton", 
    "_RespawnAmmunitionPanelView__onEscKeyDown", 
    "_RespawnAmmunitionPanelView__removeListeners", 
    "_RespawnAmmunitionPanelView__setVehicleData", 
    "_RespawnAmmunitionPanelView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "createContextMenu", 
    "createToolTip", 
    "onSwitchLayout", 
    "updateViewVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__changeSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onChangeSetupByButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onEscKeyDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__setVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.updateViewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getVehicleInfoType", 
    "vehicleInfo"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_panel_view_model.AmmunitionPanelViewModel"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel.getVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel"
}

**Additional Topics:** Vehicles

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel.vehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel"
}

**Additional Topics:** Vehicles

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags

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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl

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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings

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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.showIngameMenu

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags.getViewType (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel - **INHERITS** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._finalize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.viewModel (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__setVehicleData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onChangeSetupByButton (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._onLoading (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.createToolTip (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onEscKeyDown (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._initialize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.updateViewVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._onLoaded (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__addListeners (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__changeSetup (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__removeListeners (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.hasAnyListener (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.clear (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.register (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._finalize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createPopOver (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._onLoading (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createToolTip (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.layoutID (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.clear (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.flags (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.proxy (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.model (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_panel_view_model.AmmunitionPanelViewModel (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel.getVehicleInfoType (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel._initialize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel.vehicleInfo (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event.clear (Runtime class dictionary)