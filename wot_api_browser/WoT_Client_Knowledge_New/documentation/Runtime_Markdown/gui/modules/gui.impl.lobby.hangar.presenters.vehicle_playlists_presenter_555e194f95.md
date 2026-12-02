# gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter
- **Objects:** 102
- **Updated:** 2026-12-02 11:12:20

## Objects

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AsyncReturn", 
    "BrokenPromiseError", 
    "EditVehiclePlaylistsState", 
    "IVehiclePlaylistsController", 
    "PlaylistState", 
    "VehiclePlaylistsModel", 
    "VehiclePlaylistsPresenter", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getLobbyStateMachine", 
    "logging", 
    "showTypeParamPlaylistDialog", 
    "showVehicleHubOverview", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "STATE_ID", 
    "_EditVehiclePlaylistsState__RESTRICTED_EVENTS", 
    "_EditVehiclePlaylistsState__blurCtrl", 
    "_EditVehiclePlaylistsState__handleRestrictedEvent", 
    "_EditVehiclePlaylistsState__handleSwitchEnableFeature", 
    "_EditVehiclePlaylistsState__hangarSpace", 
    "_EditVehiclePlaylistsState__preventTransition", 
    "_EditVehiclePlaylistsState__soundExtension", 
    "_EditVehiclePlaylistsState__vehiclePlaylistsCtrl", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_VEHICLE_PLAYLISTS_BLUR_SETTINGS_KEY", 
    "_getEvents", 
    "_getRestrictions", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__preventTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.clearModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.createPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.deletePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.discardModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.generateId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.getPlaylistDataByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.initPlayLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.iterPlaylists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.saveModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.simplePlayListParser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pStrData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.updateModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.PlaylistState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EXISTING", 
    "NEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.PlaylistState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.PlaylistState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "getDirtyEdit", 
    "getEnabled", 
    "getSelectedID", 
    "getStorage", 
    "getStorageType", 
    "onCreate", 
    "onDelete", 
    "onDiscard", 
    "onGoToAboutVehicle", 
    "onModify", 
    "onSave", 
    "onSelect", 
    "onSetDirtyEdit", 
    "openDeleteConfirm", 
    "openImportConfirm", 
    "setDirtyEdit", 
    "setEnabled", 
    "setSelectedID", 
    "setStorage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getDirtyEdit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getStorageType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setDirtyEdit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_VehiclePlaylistsPresenter__closeDialog", 
    "_VehiclePlaylistsPresenter__goBack", 
    "_VehiclePlaylistsPresenter__onCreatePlaylist", 
    "_VehiclePlaylistsPresenter__onDeletePlaylist", 
    "_VehiclePlaylistsPresenter__onDirtyClean", 
    "_VehiclePlaylistsPresenter__onDirtyEditFlagChanged", 
    "_VehiclePlaylistsPresenter__onDiscardAndExit", 
    "_VehiclePlaylistsPresenter__onEnabledStatusChanged", 
    "_VehiclePlaylistsPresenter__onGoToAboutVehicle", 
    "_VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded", 
    "_VehiclePlaylistsPresenter__onModifyPlaylist", 
    "_VehiclePlaylistsPresenter__onOpenDeleteConfirm", 
    "_VehiclePlaylistsPresenter__onOpenImportConfirm", 
    "_VehiclePlaylistsPresenter__onPlaylistSaved", 
    "_VehiclePlaylistsPresenter__onSavePlaylist", 
    "_VehiclePlaylistsPresenter__onSelectPlaylist", 
    "_VehiclePlaylistsPresenter__performPlaylistCreation", 
    "_VehiclePlaylistsPresenter__performPlaylistDeletion", 
    "_VehiclePlaylistsPresenter__refillModel", 
    "_VehiclePlaylistsPresenter__showDeleteConfirmDialog", 
    "_VehiclePlaylistsPresenter__showImportConfirmDialog", 
    "_VehiclePlaylistsPresenter__showParamDialog", 
    "_VehiclePlaylistsPresenter__vehiclePlaylistsCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getSelectedID", 
    "_onLoading", 
    "_setSelectedID"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playlistStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playlistID, playlist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playlistID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent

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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter._logger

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.showTypeParamPlaylistDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.showVehicleHubOverview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getStorageType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setDirtyEdit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getDirtyEdit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._getSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._setSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__preventTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.PlaylistState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.PlaylistState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.PlaylistState._member_type_ (Runtime class dictionary)