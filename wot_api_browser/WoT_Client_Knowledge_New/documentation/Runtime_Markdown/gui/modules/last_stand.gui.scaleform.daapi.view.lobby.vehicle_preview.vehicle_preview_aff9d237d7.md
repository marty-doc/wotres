# last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview
- **Objects:** 72
- **Updated:** 2026-12-02 11:21:29

## Objects

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "HANGAR_SOUND_SETTINGS", 
    "HeroTank", 
    "IGlobalListener", 
    "LAST_STAND_HANGAR_ALIASES", 
    "LSVehiclePreview", 
    "LS_PREVIEW_ENTER", 
    "LS_PREVIEW_EXIT", 
    "R", 
    "VehiclePreview", 
    "absolute_import", 
    "backport", 
    "playSound", 
    "showHangar", 
    "showHeroTankPreview", 
    "showVehPostProgressionView"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.CameraMovementStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HANGAR_SOUND_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_HeroTank__c11nService", 
    "_HeroTank__getVehicleDescriptorByIntCD", 
    "_HeroTank__isInPreview", 
    "_HeroTank__limitedUIController", 
    "_HeroTank__updateHeroTankVisibility", 
    "_createAppearance", 
    "_hangarSpace", 
    "_heroTankCtrl", 
    "_onVehicleDestroy", 
    "_onVehicleLoaded", 
    "_updateHeroTank", 
    "_updateInteractive", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "recreateVehicle", 
    "removeModelFromScene"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__getVehicleDescriptorByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__isInPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__updateHeroTankVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._createAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.removeModelFromScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LAST_STAND_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LS_BROWSER", 
    "LS_ENTRY_POINT", 
    "LS_HANGAR", 
    "LS_HERO_PREVIEW", 
    "LS_MODULE_INFO", 
    "LS_REWARD_PATH", 
    "LS_VEHICLE_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_dispose", 
    "_populate", 
    "_processBackClick", 
    "closeView", 
    "handleSelectedEntityUpdated", 
    "onGoToPostProgressionClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._processBackClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.onGoToPostProgressionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LS_PREVIEW_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_hw_hangar_tank_preview_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LS_PREVIEW_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_hw_hangar_tank_preview_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.R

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

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_VehiclePreview__comparisonBasket", 
    "_VehiclePreview__fullUpdate", 
    "_VehiclePreview__getInfoPanelListDescription", 
    "_VehiclePreview__guiLoader", 
    "_VehiclePreview__handleWindowClose", 
    "_VehiclePreview__heroTanksControl", 
    "_VehiclePreview__onCompareBasketChanged", 
    "_VehiclePreview__onHangarCreateOrRefresh", 
    "_VehiclePreview__onOfferChanged", 
    "_VehiclePreview__onVehicleChanged", 
    "_VehiclePreview__onVehicleLoading", 
    "_VehiclePreview__onViewLoaded", 
    "_VehiclePreview__prepareItems", 
    "_VehiclePreview__settingsCore", 
    "_VehiclePreview__updateCrewTabLabel", 
    "_VehiclePreview__updateHeaderData", 
    "_VehiclePreview__updateModuleBullet", 
    "_VehiclePreview__updateTabsData", 
    "_createSelectableLogic", 
    "_dispose", 
    "_fade3DEntityAndHideTT", 
    "_getData", 
    "_getPrbEntityType", 
    "_hangarSpace", 
    "_highlight3DEntityAndShowTT", 
    "_itemsCache", 
    "_onInventoryChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_processBackClick", 
    "_resetPostProgressionBullet", 
    "closeView", 
    "handleSelectedEntityUpdated", 
    "onBackClick", 
    "onCompareClick", 
    "onGoToPostProgressionClick", 
    "onOpenInfoTab", 
    "setBottomPanel", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

**Additional Topics:** Hangar and Garage

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctxEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__prepareItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._createSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._fade3DEntityAndHideTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onInventoryChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._processBackClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._resetPostProgressionBullet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onBackClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onCompareClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onGoToPostProgressionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onOpenInfoTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setBottomPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setTopPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.showHeroTankPreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.showVehPostProgressionView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onInventoryChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._processBackClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._createSelectableLogic (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onCompareClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._fade3DEntityAndHideTT (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.closeView (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getPrbEntityType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._resetPostProgressionBullet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setBottomPanel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onBackClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onOpenInfoTab (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setTopPanel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__prepareItems (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **INHERITS** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onMouseClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.recreateVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.removeModelFromScene (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__isInPreview (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateInteractive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onEnterWorld (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateHeroTank (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onLeaveWorld (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__updateHeroTankVisibility (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleLoaded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._createAppearance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__getVehicleDescriptorByIntCD (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LAST_STAND_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.closeView (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._processBackClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **IMPORTS** -> BigWorld (Runtime module namespace reference)