# gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter
- **Objects:** 63
- **Updated:** 2026-12-02 11:11:09

## Objects

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "EventSystemEntity", 
    "HangarVehicleEvent", 
    "IVehiclePlaylistsController", 
    "ManageableVehiclePlaylistsModel", 
    "ManageableVehiclePlaylistsPresenter", 
    "ViewComponent", 
    "args2params", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity"
}

**Additional Topics:** Events and Handlers, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.addRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity"
}

**Additional Topics:** Events and Handlers, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.removeRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.HangarVehicleEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ON_CONTEXT_MENU_CLICKED", 
    "ON_HERO_TANK_DESTROY", 
    "ON_HERO_TANK_LOADED", 
    "ON_PLATOON_TANK_DESTROY", 
    "ON_PLATOON_TANK_LOADED", 
    "PLATOON_TANK_MARKER", 
    "SELECT_VEHICLE_IN_HANGAR"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "clearModifiedPlaylist", 
    "createPlaylist", 
    "deletePlaylist", 
    "discardModifiedPlaylist", 
    "generateId", 
    "getPlaylistDataByID", 
    "getSelectedID", 
    "initPlayLists", 
    "isEnabled", 
    "isModifiedPlaylistChanged", 
    "iterPlaylists", 
    "onDirtyClean", 
    "onEnabledStatusChanged", 
    "onModifiedPlaylistDiscarded", 
    "onPlaylistSaved", 
    "saveModifiedPlaylist", 
    "setInitialModifiedPlaylist", 
    "setModifiedPlaylistChanged", 
    "setSelectedID", 
    "simplePlayListParser", 
    "updateModifiedPlaylist"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.clearModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.createPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.deletePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.discardModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.generateId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.getPlaylistDataByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.initPlayLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.iterPlaylists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.saveModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.simplePlayListParser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pStrData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.updateModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "INVALID_VEHICLE_INTCD", 
    "_initialize", 
    "getIntCD", 
    "onReset", 
    "onSelectVehicle", 
    "setIntCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel.getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel.setIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ManageableVehiclePlaylistsPresenter__handleContextMenuClicked", 
    "_ManageableVehiclePlaylistsPresenter__onClose", 
    "_ManageableVehiclePlaylistsPresenter__onSelectVehicle", 
    "_ManageableVehiclePlaylistsPresenter__updateModel", 
    "_ManageableVehiclePlaylistsPresenter__vehiclePlaylistsCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__handleContextMenuClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent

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

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.HangarVehicleEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel.setIntCD (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel.getIntCD (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onClose (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__handleContextMenuClicked (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onSelectVehicle (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.addListener (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)