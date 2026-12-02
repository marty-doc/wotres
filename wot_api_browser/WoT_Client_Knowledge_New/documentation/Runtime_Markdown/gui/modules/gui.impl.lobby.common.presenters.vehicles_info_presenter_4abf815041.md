# gui.impl.lobby.common.presenters.vehicles_info_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.common.presenters.vehicles_info_presenter
- **Objects:** 93
- **Updated:** 2026-12-02 11:11:10

## Objects

### gui.impl.lobby.common.presenters.vehicles_info_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ICustomizationService", 
    "IRentalsController", 
    "VehiclesInfoModel", 
    "VehiclesInfoPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "isValidVehicleForComparing", 
    "itervalues", 
    "json", 
    "math", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.filterRentPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.getRentPackagesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices, currentRentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.getRentPriceOfPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, rentType, packageID, package)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getVehicles", 
    "getVehiclesType", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.getVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent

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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.isValidVehicleForComparing

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.common.presenters.vehicles_info_presenter.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.vehicles_info_presenter - **IMPORTS** -> json (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.vehicles_info_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter - **IMPORTS** -> math (Runtime module namespace reference)