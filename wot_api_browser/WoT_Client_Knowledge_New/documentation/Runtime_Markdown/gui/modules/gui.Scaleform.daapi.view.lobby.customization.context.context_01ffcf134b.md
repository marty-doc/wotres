# gui.Scaleform.daapi.view.lobby.customization.context.context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.context.context
- **Objects:** 340
- **Updated:** 2026-12-02 11:01:10

## Objects

### gui.Scaleform.daapi.view.lobby.customization.context.context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "Area", 
    "C11nHangarCameraManager", 
    "CustomMode", 
    "CustomizationContext", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "EditableStyleMode", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IItemsCache", 
    "SeasonType", 
    "SoftException", 
    "StyleDiffsCache", 
    "StyledMode", 
    "VehicleAnchorsUpdater", 
    "_CustomizationEvents", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "adisp_process", 
    "dependency", 
    "first", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_tankActiveCamouflage", 
    "getCommonPurchaseItems", 
    "logging", 
    "nextTick", 
    "partial", 
    "remove3DStyleIncompatibleCommonItems", 
    "removeUncommonItems", 
    "resetC11nItemsNovelty", 
    "typing", 
    "vehicleHasSlot", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.Area

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_C11nHangarCameraManager__getCameraYawPitch", 
    "_C11nHangarCameraManager__getStyleInfoDOFParams", 
    "_C11nHangarCameraManager__rotateTurretAndGun", 
    "_hangarSpace", 
    "_service", 
    "_settingsCore", 
    "currentMode", 
    "enableMovementByMouse", 
    "fini", 
    "init", 
    "isStyleInfo", 
    "locateCameraOnAnchor", 
    "locateCameraOnDecal", 
    "locateCameraToStyleInfoPreview", 
    "resetCustomizationCamera", 
    "vEntity"
  ], 
  "bases": [
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__getCameraYawPitch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__getStyleInfoDOFParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__rotateTurretAndGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.currentMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.isStyleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraOnAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraOnDecal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraToStyleInfoPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.resetCustomizationCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.vEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_CustomMode__SELFINSTALL_ITEM_TYPES", 
    "_CustomMode__configureCamouflageComponent", 
    "_CustomMode__configurePersonalNumberComponent", 
    "_CustomMode__configureProjectionDecalComponent", 
    "_CustomMode__configureProjectionDecalComponentMirror", 
    "_CustomMode__configureProjectionDecalComponentProgression", 
    "_CustomMode__configureProjectionDecalComponentScale", 
    "_CustomMode__getBaseComponent", 
    "_applyItems", 
    "_fillOutfits", 
    "_getComponent", 
    "_getRequestData", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_removeItem", 
    "_selectItem", 
    "_selectSlot", 
    "_sellItem", 
    "_unselectItem", 
    "_unselectSlot", 
    "changeCamouflageColor", 
    "changeCamouflageScale", 
    "changeItemProgression", 
    "changeProjectionDecalScale", 
    "enableEditMode", 
    "getNotModifiedItems", 
    "getPurchaseItems", 
    "installItemToAllSeasons", 
    "installItemToAllTankAreas", 
    "isPossibleToInstallItemForAllSeasons", 
    "isPossibleToInstallToAllTankAreas", 
    "mirrorDecal", 
    "previewItem", 
    "removeItemFromAllSeasons", 
    "removeItemFromAllTankAreas", 
    "removeItemPreview", 
    "removeItems", 
    "storedProgressionLevel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureCamouflageComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configurePersonalNumberComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentMirror

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item, prevItem, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item, prevItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__getBaseComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._fillOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._getRequestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchaseItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._unselectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._unselectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeCamouflageColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, paletteIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeCamouflageScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeItemProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeProjectionDecalScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.enableEditMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.getNotModifiedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.getPurchaseItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.installItemToAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, slotData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.installItemToAllTankAreas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, slotType, slotData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.isPossibleToInstallItemForAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.isPossibleToInstallToAllTankAreas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.mirrorDecal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.previewItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemFromAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemFromAllTankAreas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onlyCurrent, *intCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.storedProgressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 60, 
  "attribute_names": [
    "_CustomizationContext__getDefaultStartMode", 
    "_CustomizationContext__getStartMode", 
    "_CustomizationContext__getStartSeason", 
    "_CustomizationContext__onCacheResync", 
    "_CustomizationContext__onOutfitChanged", 
    "_CustomizationContext__onPreviewVehicleChanged", 
    "_CustomizationContext__onVehicleChangeStarted", 
    "_CustomizationContext__onVehicleChanged", 
    "_hangarSpace", 
    "_itemsCache", 
    "_service", 
    "applyItems", 
    "applyingItems", 
    "c11nCameraManager", 
    "canEditStyle", 
    "cancelChanges", 
    "carouselItems", 
    "changeMode", 
    "changeModeWithProgressionDecal", 
    "changeSeason", 
    "commonModifiedOutfit", 
    "commonOriginalOutfit", 
    "editStyle", 
    "events", 
    "fini", 
    "getNotModifedCommonItems", 
    "getPurchaseItems", 
    "hasCommonItems", 
    "init", 
    "isCommonOutfitModified", 
    "isInStyleMode", 
    "isItemsOnAnotherVeh", 
    "isModeChangeInProgress", 
    "isOutfitsModified", 
    "isProgressiveItemsExist", 
    "mode", 
    "modeId", 
    "refreshOutfit", 
    "removeOldSeasonPreview", 
    "resetItemsNovelty", 
    "returnToStyleMode", 
    "season", 
    "selectItem", 
    "selectSlot", 
    "setCarouselItems", 
    "setIsItemsOnAnotherVeh", 
    "setIsProgressiveItemsExist", 
    "styleMode", 
    "stylesDiffsCache", 
    "unselectItem", 
    "unselectSlot", 
    "updateCommonOutfits", 
    "updateOutfits", 
    "vehicle", 
    "vehicleAnchorsUpdater"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getDefaultStartMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getStartMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getStartSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onOutfitChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onPreviewVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.applyingItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.c11nCameraManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.canEditStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.carouselItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeModeWithProgressionDecal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.commonModifiedOutfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.commonOriginalOutfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.editStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.getNotModifedCommonItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.getPurchaseItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.hasCommonItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isCommonOutfitModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isInStyleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleModeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isItemsOnAnotherVeh

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isModeChangeInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isProgressiveItemsExist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.mode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.modeId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.refreshOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.removeOldSeasonPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.resetItemsNovelty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.returnToStyleMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.season

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setCarouselItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, carouselItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setIsItemsOnAnotherVeh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setIsProgressiveItemsExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.styleMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.stylesDiffsCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.unselectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.unselectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.updateCommonOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.updateOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.vehicleAnchorsUpdater

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationModes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BASE_STYLES", 
    "CUSTOM", 
    "STYLES", 
    "STYLE_2D", 
    "STYLE_2D_EDITABLE", 
    "STYLE_3D"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ALL", 
    "ALWAYS_ENABLED", 
    "ATTACHMENTS", 
    "CAMOUFLAGES", 
    "DEFAULT", 
    "EMBLEMS", 
    "INSCRIPTIONS", 
    "ITEM_TYPES", 
    "MODES", 
    "MODIFICATIONS", 
    "PAINTS", 
    "PROJECTION_DECALS", 
    "REGIONS", 
    "SLOT_TYPES", 
    "STAT_TRACKERS", 
    "STYLES", 
    "STYLES_2D", 
    "STYLES_3D", 
    "TABS_WITH_RARITY", 
    "TAB_NAMES", 
    "TAB_TO_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_EditableStyleMode__getSuitableIntCD", 
    "_EditableStyleMode__installItemToAllAreas", 
    "_EditableStyleMode__processDependentTypes", 
    "_EditableStyleMode__saveDiffs", 
    "_applyItems", 
    "_cancelChanges", 
    "_fillOutfits", 
    "_getAnchorVOs", 
    "_installItem", 
    "_iterOutfitsWithoutItem", 
    "_onStart", 
    "_onStop", 
    "_onVehicleChangeStarted", 
    "_removeItem", 
    "_selectItem", 
    "_selectSlot", 
    "_sellItem", 
    "_settingsCore", 
    "_validateItem", 
    "baseOutfits", 
    "changeCamouflageColor", 
    "changeCamouflageScale", 
    "clearStyle", 
    "getAnchorParams", 
    "getComponentFromSlot", 
    "getDependenciesData", 
    "getItemFromSlot", 
    "getItemInventoryCount", 
    "getPurchaseItems", 
    "getSlotDataFromBaseOutfit", 
    "getSlotDataFromSlot", 
    "getStyleProgressionLevel", 
    "installItemToAllSeasons", 
    "isBaseItem", 
    "isPossibleToInstallItemForAllSeasons", 
    "style"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__getSuitableIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unsuitableItem, dependentByType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__installItemToAllAreas

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__processDependentTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selItemTypeID, selItemID, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__saveDiffs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._fillOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._iterOutfitsWithoutItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._validateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.baseOutfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.changeCamouflageColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, paletteIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.changeCamouflageScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.clearStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getComponentFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getDependenciesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getItemFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getItemInventoryCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getPurchaseItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getSlotDataFromBaseOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getSlotDataFromSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getStyleProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.installItemToAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, slotData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.isBaseItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.isPossibleToInstallItemForAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Camera and View, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_StyleDiffsCache__service", 
    "clearDiffs", 
    "clearModeDiffs", 
    "fini", 
    "getDiff", 
    "getDiffs", 
    "saveDiff", 
    "saveDiffs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.clearDiffs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.clearModeDiffs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, is3D)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.getDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.getDiffs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.saveDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style, season, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.saveDiffs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style, diffs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "STYLE_SLOT", 
    "_applyItems", 
    "_cancelChanges", 
    "_fillOutfits", 
    "_getAnchorVOs", 
    "_getAppliedItems", 
    "_getRequestData", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_onStart", 
    "_onVehicleChangeStarted", 
    "_removeItem", 
    "_selectItem", 
    "_sellItem", 
    "_settingsCore", 
    "changeAutoRent", 
    "changeStyleProgressionLevel", 
    "clearStyle", 
    "getDependenciesData", 
    "getPurchaseItems", 
    "getStyleInfo", 
    "getStyleProgressionLevel", 
    "isAutoRentEnabled", 
    "modifiedStyle", 
    "originalStyle", 
    "prolongRent", 
    "removeStyle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._fillOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getAnchorVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getAppliedItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getRequestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchaseItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._installItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._isOutfitsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._onStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._removeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.changeAutoRent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.changeStyleProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, toLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.clearStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getDependenciesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getPurchaseItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getStyleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getStyleProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.isAutoRentEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.modifiedStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.originalStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.prolongRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.removeStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_VehicleAnchorsUpdater__changeAnchorsStates", 
    "_VehicleAnchorsUpdater__delAllAnchors", 
    "_VehicleAnchorsUpdater__hangarSpace", 
    "_VehicleAnchorsUpdater__onAnchorHovered", 
    "_VehicleAnchorsUpdater__onAnchorUnhovered", 
    "_VehicleAnchorsUpdater__onCarouselItemSelected", 
    "_VehicleAnchorsUpdater__onCarouselItemUnselected", 
    "_VehicleAnchorsUpdater__onChangesCanceled", 
    "_VehicleAnchorsUpdater__onInterfaceScaleChanged", 
    "_VehicleAnchorsUpdater__onItemInstalled", 
    "_VehicleAnchorsUpdater__onItemsRemoved", 
    "_VehicleAnchorsUpdater__onPropertySheetHidden", 
    "_VehicleAnchorsUpdater__onPropertySheetShown", 
    "_VehicleAnchorsUpdater__onSeasonChanged", 
    "_VehicleAnchorsUpdater__onVehicleChangeStarted", 
    "_VehicleAnchorsUpdater__onVehicleChanged", 
    "_VehicleAnchorsUpdater__onVehicleLoadFinished", 
    "_VehicleAnchorsUpdater__onVehicleLoadStarted", 
    "_VehicleAnchorsUpdater__resetCollisions", 
    "_VehicleAnchorsUpdater__service", 
    "_VehicleAnchorsUpdater__setCollisions", 
    "_VehicleAnchorsUpdater__settingsCore", 
    "_VehicleAnchorsUpdater__spreadAnchorsApart", 
    "_VehicleAnchorsUpdater__subscribeToAppearanceChange", 
    "_VehicleAnchorsUpdater__unsubscribeFromAppearanceChange", 
    "_VehicleAnchorsUpdater__updateAnchorsState", 
    "_VehicleAnchorsUpdater__updateAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateAttachmentAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateDecalAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateProjectionDecalAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateRegionsAnchorsVisability", 
    "attachMenuToAnchor", 
    "changeAnchorParams", 
    "displayLine", 
    "displayMenu", 
    "getAnchorState", 
    "getProcessedAnchor", 
    "hideAllAnchors", 
    "onAnchorStateChanged", 
    "onCameraLocated", 
    "registerInscriptionController", 
    "setAnchorShift", 
    "setAnchors", 
    "setMainView", 
    "setMenuParams", 
    "startUpdater", 
    "stopUpdater", 
    "updateAnchorPositionAndNormal"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__changeAnchorsStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__delAllAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorUnhovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemUnselected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onChangesCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onInterfaceScaleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId, season, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemsRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onSeasonChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__resetCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__setCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__spreadAnchorsApart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibleAnchors)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__subscribeToAppearanceChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__unsubscribeFromAppearanceChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsVisability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAttachmentAnchorsVisability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateDecalAnchorsVisability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateProjectionDecalAnchorsVisability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateRegionsAnchorsVisability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.attachMenuToAnchor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.changeAnchorParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.displayLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, display)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.displayMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, display)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.getAnchorState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.getProcessedAnchor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.hideAllAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.onAnchorStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.onCameraLocated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.registerInscriptionController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inscriptionController, inputLines)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setAnchorShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, displayObjects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setMainView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, displayObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setMenuParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuDisplayObject, menuWidth, menuHeight, menuCenterX, menuCenterY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.startUpdater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.stopUpdater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.updateAnchorPositionAndNormal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, position, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context._logger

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

### gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_adisp_process__hideWaiting", 
    "_adisp_process__nextWaiting", 
    "_adisp_process__stepCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__nextWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__stepCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.g_tankActiveCamouflage

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.getCommonPurchaseItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.remove3DStyleIncompatibleCommonItems

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.context.context.removeUncommonItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.resetC11nItemsNovelty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.vehicleHasSlot

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__getBaseComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.storedProgressionLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureCamouflageComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.installItemToAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeItemProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.previewItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeCamouflageScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentMirror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeCamouflageColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.enableEditMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemFromAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.installItemToAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemFromAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeProjectionDecalScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.getNotModifiedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configurePersonalNumberComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.isPossibleToInstallItemForAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.isPossibleToInstallToAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.mirrorDecal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__stepCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__nextWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.context.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getDependenciesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getStyleProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.changeStyleProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.originalStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._onStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.isAutoRentEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.changeAutoRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.clearStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.removeStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.modifiedStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.prolongRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.context - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.context - **EXPOSES_RUNTIME_INSTANCE** -> gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.context - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.context - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__getCameraYawPitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.resetCustomizationCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.vEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.currentMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.isStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__rotateTurretAndGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__getStyleInfoDOFParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraOnDecal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraOnAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraToStyleInfoPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.enableMovementByMouse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.getDiffs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.saveDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.saveDiffs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.clearModeDiffs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.getDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.clearDiffs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **INHERITS** -> gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getDependenciesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getSlotDataFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getStyleProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onStop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__saveDiffs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.style (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getComponentFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.changeCamouflageScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.clearStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._validateItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.changeCamouflageColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getItemInventoryCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.installItemToAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__installItemToAllAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.isBaseItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__processDependentTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.isPossibleToInstallItemForAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.baseOutfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__getSuitableIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getSlotDataFromBaseOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._iterOutfitsWithoutItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getItemFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isModeChangeInProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isInStyleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isProgressiveItemsExist (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onPreviewVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setIsProgressiveItemsExist (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.commonOriginalOutfit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getDefaultStartMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isItemsOnAnotherVeh (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeModeWithProgressionDecal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.applyingItems (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.editStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.canEditStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.commonModifiedOutfit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.getNotModifedCommonItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.resetItemsNovelty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.hasCommonItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.updateCommonOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.stylesDiffsCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.vehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.events (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.styleMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onOutfitChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.season (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getStartSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.vehicleAnchorsUpdater (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isCommonOutfitModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.removeOldSeasonPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.carouselItems (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.refreshOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setCarouselItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getStartMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.modeId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.updateOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.mode (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setIsItemsOnAnotherVeh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.c11nCameraManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.returnToStyleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.updateAnchorPositionAndNormal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.getAnchorState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.changeAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onSeasonChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setMenuParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setMainView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.getProcessedAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onChangesCanceled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.attachMenuToAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.displayLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.hideAllAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateRegionsAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.stopUpdater (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.startUpdater (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.onCameraLocated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__subscribeToAppearanceChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__changeAnchorsStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.registerInscriptionController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAttachmentAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setAnchorShift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__spreadAnchorsApart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.displayMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateDecalAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onInterfaceScaleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorUnhovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__setCollisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.onAnchorStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__delAllAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__unsubscribeFromAppearanceChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__resetCollisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateProjectionDecalAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemsRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.context - **IMPORTS** -> Event (Runtime module namespace reference)