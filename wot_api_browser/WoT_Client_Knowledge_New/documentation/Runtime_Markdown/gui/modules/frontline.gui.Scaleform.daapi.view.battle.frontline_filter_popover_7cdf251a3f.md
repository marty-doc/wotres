# frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover
- **Objects:** 29
- **Updated:** 2026-12-02 10:59:02

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_filter_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FILTER_KEYS", 
    "FILTER_POPOVER_SECTION", 
    "FrontlineBattleTankCarouselFilterPopover", 
    "FrontlineCarouselFilterPopoverMeta", 
    "IVehiclePlaylistsController", 
    "absolute_import", 
    "dependency"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FILTER_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BONUS", 
    "CAN_INSTALL_ATTACHMENTS", 
    "CLAN_RENTED", 
    "CRYSTALS", 
    "ELITE", 
    "EVENT", 
    "FAVORITE", 
    "FREE_XP_RESERVE", 
    "IGR", 
    "OWN_3D_STYLE", 
    "PREMIUM", 
    "RANKED", 
    "RENTED", 
    "SEARCH_NAME_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FILTER_POPOVER_SECTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "HIDDEN", 
    "LEVELS", 
    "NATIONS", 
    "PROGRESSIONS", 
    "ROLES", 
    "ROLES_WITH_EXTRA", 
    "SPECIALS", 
    "TEXT_SEARCH", 
    "VEHICLE_TYPES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BASE_SPECIALS_LIST", 
    "_FrontlineBattleTankCarouselFilterPopover__vehiclePlaylistsCtrl", 
    "_generateMapping", 
    "_getInitialVO", 
    "onPlayListsChange", 
    "setTankCarousel"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover._generateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover._getInitialVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters, xpRateMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover.onPlayListsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playListId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover.setTankCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, carousel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_updatePlayListsS", 
    "onPlayListsChange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta.as_updatePlayListsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta.onPlayListsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playListId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.clearModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.createPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.deletePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.discardModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.generateId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.getPlaylistDataByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.initPlayLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.iterPlaylists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.saveModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.simplePlayListParser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pStrData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.updateModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FILTER_POPOVER_SECTION - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FILTER_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta.as_updatePlayListsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta.onPlayListsChange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover - **INHERITS** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover._getInitialVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover._generateMapping (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover.onPlayListsChange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover.setTankCarousel (Runtime class dictionary)