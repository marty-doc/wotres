# gui.customization.service

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/gui.customization.service
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:56

## Objects

### gui.customization.service

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/customization/service.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ApplyArea", 
    "Area", 
    "BigWorld", 
    "C11N_ITEM_TYPE_MAP", 
    "C11N_VIEW_IDS_THAT_SUSPEND_HIGHLIGHTER", 
    "C11nId", 
    "CGF", 
    "CUSTOMIZATION_CAMERA_NAME", 
    "CustQuestsCache", 
    "Customization", 
    "CustomizationContext", 
    "CustomizationOutfit", 
    "CustomizationService", 
    "CustomizationType", 
    "CustomizationsBuyer", 
    "CustomizationsSeller", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "HangarCameraSystem", 
    "HighlightingMode", 
    "ICustomizationService", 
    "IEventsCache", 
    "IGuiItemsFactory", 
    "IGuiLoader", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "ItemsCollection", 
    "Math", 
    "Outfit", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "SeasonType", 
    "SystemMessages", 
    "Vehicle", 
    "VehicleDescr", 
    "ViewStatus", 
    "Windowing", 
    "_ServiceHelpersMixin", 
    "_ServiceItemShopMixin", 
    "_logger", 
    "adisp_process", 
    "chain", 
    "createNationalEmblemComponents", 
    "dependency", 
    "deserializeToken", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_tankActiveCamouflage", 
    "getC11nQuestsConfig", 
    "getStyleProgressionOutfit", 
    "isC11nQuest", 
    "logging", 
    "makeCallbackWeak", 
    "makeIntCompactDescrByID", 
    "math", 
    "nations", 
    "parseOutfitDescr", 
    "time_utils", 
    "typing", 
    "vehicleHasSlot", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ApplyArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ApplyArea"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Area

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.C11nId

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

C11nId(areaId, slotType, regionIdx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaId", 
    "regionIdx", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.C11nId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.C11nId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11nId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.C11nId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11nId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.C11nId.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.C11nId.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.C11nId.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.C11nId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustQuestsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_groupByToken", 
    "addQuest", 
    "asDict", 
    "copy", 
    "setFinishTime", 
    "updateQuests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.CustQuestsCache.addQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, et, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustQuestsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.CustQuestsCache.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustQuestsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.CustQuestsCache.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustQuestsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.CustQuestsCache.setFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId, level, finishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustQuestsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.CustQuestsCache.updateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, custQuestCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustQuestsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.CustomizationContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext._CustomizationContext__getDefaultStartMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext._CustomizationContext__getStartMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext._CustomizationContext__getStartSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext._CustomizationContext__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext._CustomizationContext__onOutfitChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext._CustomizationContext__onPreviewVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext._CustomizationContext__onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext._CustomizationContext__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.applyingItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.c11nCameraManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext.canEditStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.cancelChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.carouselItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.customization.service.CustomizationContext.changeMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext.changeModeWithProgressionDecal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext.changeSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.commonModifiedOutfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.commonOriginalOutfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.editStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.getNotModifedCommonItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.getPurchaseItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.hasCommonItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.isCommonOutfitModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.isInStyleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleModeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext.isItemsOnAnotherVeh

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.isModeChangeInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext.isOutfitsModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.isProgressiveItemsExist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.mode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext.modeId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext.refreshOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.removeOldSeasonPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.resetItemsNovelty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.returnToStyleMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext.season

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.selectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.setCarouselItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, carouselItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Localization and Text

### gui.customization.service.CustomizationContext.setIsItemsOnAnotherVeh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.setIsProgressiveItemsExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.styleMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationContext.stylesDiffsCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.unselectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.unselectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.updateCommonOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.updateOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationContext.vehicleAnchorsUpdater

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.customization.service.CustomizationOutfit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "applyAreaBitmaskToDict", 
    "applyDiff", 
    "attachments", 
    "camouflages", 
    "countComponents", 
    "customType", 
    "decals", 
    "dismountComponents", 
    "dismountUnsuitableComponents", 
    "empty", 
    "fields", 
    "getDiff", 
    "getGunInsignias", 
    "getInvisibilityCamouflageId", 
    "insignias", 
    "makeCompDescr", 
    "modifications", 
    "paints", 
    "personal_numbers", 
    "projection_decals", 
    "removeComponent", 
    "removeComponents", 
    "sequences", 
    "serial_number", 
    "shrinkAreaBitmask", 
    "slotIdToDict", 
    "stat_trackers", 
    "styleId", 
    "styleProgressionLevel", 
    "wipe"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationOutfit.applyAreaBitmaskToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationOutfit.applyDiff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationOutfit.countComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.customization.service.CustomizationOutfit.dismountComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.customization.service.CustomizationOutfit.dismountUnsuitableComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, oldVehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.customization.service.CustomizationOutfit.empty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationOutfit.getDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationOutfit.getGunInsignias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationOutfit.getInvisibilityCamouflageId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** Detection and Visibility

### gui.customization.service.CustomizationOutfit.makeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationOutfit.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.customization.service.CustomizationOutfit.removeComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.customization.service.CustomizationOutfit.shrinkAreaBitmask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationOutfit.slotIdToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationOutfit.wipe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationOutfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_getMsgCtx", 
    "_getTotalPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsBuyer._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationsBuyer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsBuyer._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationsBuyer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsBuyer._getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationsBuyer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationsBuyer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationsBuyer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsSeller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_getMsgCtx", 
    "_getTotalPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsSeller._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationsSeller"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsSeller._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationsSeller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsSeller._getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationsSeller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationsSeller"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.CustomizationsSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.CustomizationsSeller"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.customization.service.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

### gui.customization.service.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.service.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.service.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Graphics and Rendering

### gui.customization.service.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Graphics and Rendering

### gui.customization.service.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.service.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.service.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.service.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.service.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.service.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.customization.service.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.service.IGuiItemsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.customization.service.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.service.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.customization.service.IHangarSpace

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

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Damage and Destruction, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Entities and Components, Hangar and Garage, BigWorld Engine, Equipment and Consumables

### gui.customization.service.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Entities and Components, Hangar and Garage, BigWorld Engine, Equipment and Consumables

### gui.customization.service.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Store and Purchases

### gui.customization.service.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.customization.service.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Store and Purchases

### gui.customization.service.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.customization.service.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.customization.service.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, BigWorld Engine, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, File System and Packages, User Interface

### gui.customization.service.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.customization.service.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.customization.service.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.customization.service.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.customization.service.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Detection and Visibility, Equipment and Consumables, User Interface

### gui.customization.service.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ItemsCollection.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.ItemsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit._Outfit__getTypeRegions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit._construct

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit._validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Security and Validation

### gui.customization.service.Outfit.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.customization.service.Outfit.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.containers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.customizationDisplayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.customization.service.Outfit.has

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.hull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Security and Validation

### gui.customization.service.Outfit.invalidateItemsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.itemsCounter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.itemsFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.misc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.originalCustomizationDisplayType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.patch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.progressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.service.Outfit.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.customization.service.Outfit.removeStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.setContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.setProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.service.Outfit.setSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.slots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.slotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.Outfit.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.customization.service.Outfit.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.RequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.service.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.SeasonType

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.SeasonType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.VehicleDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr=, typeID=, typeName=, xmlPath=, extData=, forceUpdateAttrs=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.ViewStatus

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

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_getVehicleCD", 
    "buyItems", 
    "eventsCache", 
    "getAppliedAttachments", 
    "getCommonOutfit", 
    "getCurrentOutfit", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getVehiclesWithAttachmentSlot", 
    "hangarSpace", 
    "isNationalOutfitInstalled", 
    "isStyleInstalled", 
    "itemsCache", 
    "itemsFactory", 
    "sellItem", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin._getVehicleCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service._ServiceHelpersMixin.buyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin.getAppliedAttachments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin.getCommonOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin.getVehiclesWithAttachmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service._ServiceHelpersMixin.isNationalOutfitInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin.sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._ServiceHelpersMixin.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service._ServiceHelpersMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.customization.service.adisp_process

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.customization.service.adisp_process._adisp_process__hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.adisp_process"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.customization.service.adisp_process._adisp_process__nextWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.adisp_process"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.customization.service.adisp_process._adisp_process__stepCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.adisp_process"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.service.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.customization.service.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.createNationalEmblemComponents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.customization.service.deserializeToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.customization.service.getC11nQuestsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.getStyleProgressionOutfit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.customization.service.isC11nQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.customization.service.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.customization.service.parseOutfitDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfitDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.customization.service.vehicleHasSlot

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

## Relationships

- gui.customization.service._ServiceHelpersMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.buyItems (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin._getVehicleCD (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.getAppliedAttachments (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.getCurrentStyle (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.isStyleInstalled (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.getEmptyOutfit (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.isNationalOutfitInstalled (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.getCommonOutfit (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.tryOnOutfit (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.getCustomOutfit (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.getCurrentOutfit (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.sellItem (Runtime class dictionary)
- gui.customization.service._ServiceHelpersMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceHelpersMixin.getVehiclesWithAttachmentSlot (Runtime class dictionary)
- gui.customization.service.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.customization.service.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.RequestCriteria - **DECLARES_METHOD** -> gui.customization.service.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.customization.service.RequestCriteria - **DECLARES_METHOD** -> gui.customization.service.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.customization.service.RequestCriteria - **DECLARES_METHOD** -> gui.customization.service.RequestCriteria.getConditions (Runtime class dictionary)
- gui.customization.service.RequestCriteria - **DECLARES_PROPERTY** -> gui.customization.service.RequestCriteria.conditions (Runtime property descriptor)
- gui.customization.service.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.chain - **DECLARES_METHOD** -> gui.customization.service.chain.from_iterable (Runtime class dictionary)
- gui.customization.service.chain - **DECLARES_METHOD** -> gui.customization.service.chain.next (Runtime class dictionary)
- gui.customization.service.ItemsCollection - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.customization.service.ItemsCollection - **DECLARES_METHOD** -> gui.customization.service.ItemsCollection.filter (Runtime class dictionary)
- gui.customization.service.CustomizationsSeller - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.customization.service.CustomizationsSeller - **DECLARES_METHOD** -> gui.customization.service.CustomizationsSeller._successHandler (Runtime class dictionary)
- gui.customization.service.CustomizationsSeller - **DECLARES_METHOD** -> gui.customization.service.CustomizationsSeller._getTotalPrice (Runtime class dictionary)
- gui.customization.service.CustomizationsSeller - **DECLARES_METHOD** -> gui.customization.service.CustomizationsSeller._request (Runtime class dictionary)
- gui.customization.service.CustomizationsSeller - **DECLARES_METHOD** -> gui.customization.service.CustomizationsSeller._errorHandler (Runtime class dictionary)
- gui.customization.service.CustomizationsSeller - **DECLARES_METHOD** -> gui.customization.service.CustomizationsSeller._getMsgCtx (Runtime class dictionary)
- gui.customization.service.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.ApplyArea - **DECLARES_METHOD** -> gui.customization.service.ApplyArea.getAppliedCount (Runtime class dictionary)
- gui.customization.service - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.customization.service.C11nId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.customization.service.C11nId - **DECLARES_PROPERTY** -> gui.customization.service.C11nId.slotType (Runtime property descriptor)
- gui.customization.service.C11nId - **DECLARES_METHOD** -> gui.customization.service.C11nId._make (Runtime class dictionary)
- gui.customization.service.C11nId - **DECLARES_PROPERTY** -> gui.customization.service.C11nId.areaId (Runtime property descriptor)
- gui.customization.service.C11nId - **DECLARES_METHOD** -> gui.customization.service.C11nId._replace (Runtime class dictionary)
- gui.customization.service.C11nId - **DECLARES_METHOD** -> gui.customization.service.C11nId._asdict (Runtime class dictionary)
- gui.customization.service.C11nId - **DECLARES_PROPERTY** -> gui.customization.service.C11nId.regionIdx (Runtime property descriptor)
- gui.customization.service.adisp_process - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.adisp_process - **DECLARES_METHOD** -> gui.customization.service.adisp_process._adisp_process__hideWaiting (Runtime class dictionary)
- gui.customization.service.adisp_process - **DECLARES_METHOD** -> gui.customization.service.adisp_process._adisp_process__stepCallback (Runtime class dictionary)
- gui.customization.service.adisp_process - **DECLARES_METHOD** -> gui.customization.service.adisp_process._adisp_process__nextWaiting (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.customization.service.IGuiItemsFactory - **DECLARES_METHOD** -> gui.customization.service.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.customization.service.CustomizationsBuyer - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.customization.service.CustomizationsBuyer - **DECLARES_METHOD** -> gui.customization.service.CustomizationsBuyer._successHandler (Runtime class dictionary)
- gui.customization.service.CustomizationsBuyer - **DECLARES_METHOD** -> gui.customization.service.CustomizationsBuyer._getTotalPrice (Runtime class dictionary)
- gui.customization.service.CustomizationsBuyer - **DECLARES_METHOD** -> gui.customization.service.CustomizationsBuyer._request (Runtime class dictionary)
- gui.customization.service.CustomizationsBuyer - **DECLARES_METHOD** -> gui.customization.service.CustomizationsBuyer._errorHandler (Runtime class dictionary)
- gui.customization.service.CustomizationsBuyer - **DECLARES_METHOD** -> gui.customization.service.CustomizationsBuyer._getMsgCtx (Runtime class dictionary)
- gui.customization.service - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.customization.service.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.customization.service.IItemsCache - **DECLARES_PROPERTY** -> gui.customization.service.IItemsCache.waitForSync (Runtime property descriptor)
- gui.customization.service.IItemsCache - **DECLARES_PROPERTY** -> gui.customization.service.IItemsCache.items (Runtime property descriptor)
- gui.customization.service.IItemsCache - **DECLARES_PROPERTY** -> gui.customization.service.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.customization.service.IItemsCache - **DECLARES_METHOD** -> gui.customization.service.IItemsCache.update (Runtime class dictionary)
- gui.customization.service.IItemsCache - **DECLARES_METHOD** -> gui.customization.service.IItemsCache.fini (Runtime class dictionary)
- gui.customization.service.IItemsCache - **DECLARES_METHOD** -> gui.customization.service.IItemsCache.init (Runtime class dictionary)
- gui.customization.service.IItemsCache - **DECLARES_METHOD** -> gui.customization.service.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.customization.service.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.SeasonType - **DECLARES_METHOD** -> gui.customization.service.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.customization.service - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.customization.service - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.customization.service.CustQuestsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.CustQuestsCache - **DECLARES_METHOD** -> gui.customization.service.CustQuestsCache.asDict (Runtime class dictionary)
- gui.customization.service.CustQuestsCache - **DECLARES_METHOD** -> gui.customization.service.CustQuestsCache.updateQuests (Runtime class dictionary)
- gui.customization.service.CustQuestsCache - **DECLARES_METHOD** -> gui.customization.service.CustQuestsCache.setFinishTime (Runtime class dictionary)
- gui.customization.service.CustQuestsCache - **DECLARES_METHOD** -> gui.customization.service.CustQuestsCache.addQuest (Runtime class dictionary)
- gui.customization.service.CustQuestsCache - **DECLARES_METHOD** -> gui.customization.service.CustQuestsCache.copy (Runtime class dictionary)
- gui.customization.service.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.IEventsCache - **DECLARES_PROPERTY** -> gui.customization.service.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getGroups (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_PROPERTY** -> gui.customization.service.IEventsCache.prefetcher (Runtime property descriptor)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.fini (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_PROPERTY** -> gui.customization.service.IEventsCache.questsProgress (Runtime property descriptor)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getCompensation (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_PROPERTY** -> gui.customization.service.IEventsCache.isStarted (Runtime property descriptor)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.start (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getQuests (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_PROPERTY** -> gui.customization.service.IEventsCache.waitForSync (Runtime property descriptor)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.stop (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.init (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.clear (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getRentAction (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getEvents (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getActions (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.update (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getItemAction (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.customization.service.IEventsCache - **DECLARES_METHOD** -> gui.customization.service.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.customization.service.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.customization.service.CustomizationContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.cancelChanges (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.isModeChangeInProgress (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.isInStyleMode (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.isProgressiveItemsExist (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext._CustomizationContext__onPreviewVehicleChanged (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.setIsProgressiveItemsExist (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.commonOriginalOutfit (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.fini (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext._CustomizationContext__getDefaultStartMode (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.isItemsOnAnotherVeh (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.changeModeWithProgressionDecal (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.applyingItems (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.editStyle (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.canEditStyle (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.changeMode (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.commonModifiedOutfit (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.getNotModifedCommonItems (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.resetItemsNovelty (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.hasCommonItems (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.init (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.updateCommonOutfits (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.stylesDiffsCache (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext._CustomizationContext__onCacheResync (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.vehicle (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.events (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.styleMode (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext._CustomizationContext__onOutfitChanged (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.season (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.changeSeason (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext._CustomizationContext__onVehicleChangeStarted (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.applyItems (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.unselectItem (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.isOutfitsModified (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext._CustomizationContext__getStartSeason (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.vehicleAnchorsUpdater (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.isCommonOutfitModified (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.removeOldSeasonPreview (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.carouselItems (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.refreshOutfit (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.setCarouselItems (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.getPurchaseItems (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.selectItem (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.unselectSlot (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext._CustomizationContext__getStartMode (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.modeId (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.updateOutfits (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.mode (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.selectSlot (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.setIsItemsOnAnotherVeh (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationContext.c11nCameraManager (Runtime property descriptor)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext.returnToStyleMode (Runtime class dictionary)
- gui.customization.service.CustomizationContext - **DECLARES_METHOD** -> gui.customization.service.CustomizationContext._CustomizationContext__onVehicleChanged (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.removeComponents (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.countComponents (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.removeComponent (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.wipe (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.applyDiff (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- gui.customization.service.CustomizationOutfit - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationOutfit.empty (Runtime property descriptor)
- gui.customization.service.CustomizationOutfit - **DECLARES_METHOD** -> gui.customization.service.CustomizationOutfit.getDiff (Runtime class dictionary)
- gui.customization.service.Outfit - **INHERITS** -> gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.setContainer (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.invalidate (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.setSerialNumber (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.misc (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.diff (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.slots (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.id (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.style (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit._validateVehicle (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit._construct (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.turret (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.getContainer (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.isEmpty (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.removePreview (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.vehicleCD (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.has (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.containers (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.itemsCounter (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.hull (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.chassis (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.modelsSet (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.copy (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.progressionLevel (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.items (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.clear (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.serialNumber (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.gun (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.patch (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.adjust (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.removeStyle (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.slotsData (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.isEqual (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.discard (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.itemsFull (Runtime class dictionary)
- gui.customization.service.Outfit - **DECLARES_PROPERTY** -> gui.customization.service.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.customization.service.Outfit - **DECLARES_METHOD** -> gui.customization.service.Outfit.pack (Runtime class dictionary)
- gui.customization.service - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.customization.service - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.customization.service - **IMPORTS** -> math (Runtime module namespace reference)
- gui.customization.service.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.buyItems (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.fini (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.createCtx (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getStyles (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.init (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getPaints (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getItems (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_PROPERTY** -> gui.customization.service.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_PROPERTY** -> gui.customization.service.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getCtx (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.customization.service.ICustomizationService - **DECLARES_METHOD** -> gui.customization.service.ICustomizationService.sellItem (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_PROPERTY** -> gui.customization.service.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_PROPERTY** -> gui.customization.service.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_PROPERTY** -> gui.customization.service.IHangarSpace.space (Runtime property descriptor)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.init (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.destroy (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_PROPERTY** -> gui.customization.service.IHangarSpace.isPremium (Runtime property descriptor)
- gui.customization.service.IHangarSpace - **DECLARES_PROPERTY** -> gui.customization.service.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.customization.service.IHangarSpace - **DECLARES_PROPERTY** -> gui.customization.service.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.customization.service.IHangarSpace - **DECLARES_PROPERTY** -> gui.customization.service.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_PROPERTY** -> gui.customization.service.IHangarSpace.spaceID (Runtime property descriptor)
- gui.customization.service.IHangarSpace - **DECLARES_PROPERTY** -> gui.customization.service.IHangarSpace.spacePath (Runtime property descriptor)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.customization.service.IHangarSpace - **DECLARES_PROPERTY** -> gui.customization.service.IHangarSpace.inited (Runtime property descriptor)
- gui.customization.service.IHangarSpace - **DECLARES_PROPERTY** -> gui.customization.service.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.customization.service.IHangarSpace - **DECLARES_METHOD** -> gui.customization.service.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.customization.service - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.customization.service.HighlightingMode - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.customization.service - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.customization.service.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.customization.service.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_PROPERTY** -> gui.customization.service.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.update (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.clear (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.customization.service.ILobbyContext - **DECLARES_PROPERTY** -> gui.customization.service.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.customization.service.ILobbyContext - **DECLARES_METHOD** -> gui.customization.service.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.customization.service.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.typeDescr (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.hasTurrets (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.roleLabel (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.radio (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.lastCrew (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._getShortInfo (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isGroupReady (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isLocked (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.roleActions (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.consumables (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.settings (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.gun (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.initCrew (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getAnchors (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.clanLock (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.optDevices (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.postProgression (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.tags (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._buildCrew (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.searchableUserName (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isSelected (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.mayRent (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.miscAttrs (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.setOutfits (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isEvent (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isPurchased (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.chassis (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.bonuses (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._compare (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.buyPrices (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.canSell (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isWotPlus (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.turret (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isInBattle (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.lock (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isCollectible (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.type (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.engine (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isInUnit (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.iconContour (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.battleBoosters (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.repairCost (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.setupLayouts (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getMechanics (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.discountPercentage (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.hasConsumables (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isScout (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.restorePrice (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.longUserName (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isXPToTman (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.setCustomState (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.hasStyle (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.typeUserName (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.clearCustomState (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.mayPurchase (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.hasOutfit (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isFavorite (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.iconSmall (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.hasLockMode (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isObserver (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.unlockedBy (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.canTradeIn (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isExternalRent (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isBroken (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.crew (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isRented (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isSecret (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rentCompensation (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.name (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.level (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.canTradeOff (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getRentPackage (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isPremium (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.groupIDs (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isTelecom (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isUnique (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.health (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.invID (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isRentable (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.hasShells (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._getDescriptor (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isFullyElite (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.modules (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.outfits (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.iconUnique (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.minRentDuration (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getShopIcon (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.xp (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.shells (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isDisabled (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.mayRestore (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isCrewFull (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._mayPurchase (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getState (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isAlive (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.compactDescr (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.battleAbilities (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isElite (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isSpecial (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.fuelTank (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.fullDescription (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rentPackages (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.copyCrew (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.crewIndices (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._sortByType (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.hasCrew (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getCustomState (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.modelState (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.role (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isModeHidden (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.minRentPrice (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.icon (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.userName (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getOutfit (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.installPostProgression (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.shortUserName (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_PROPERTY** -> gui.customization.service.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.customization.service.Vehicle - **DECLARES_METHOD** -> gui.customization.service.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.customization.service - **IMPORTS** -> Windowing (Runtime module namespace reference)
- gui.customization.service - **EXPOSES_RUNTIME_INSTANCE** -> gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui.customization.service - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.customization.service.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.update (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.tick (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.customization.service.HangarCameraSystem - **DECLARES_METHOD** -> gui.customization.service.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.customization.service.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.customization.service - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.customization.service - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.customization.service - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.customization.service - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.customization.service.CustomizationService - **INHERITS** -> gui.customization.service._ServiceItemShopMixin (Runtime class __bases__)
- gui.customization.service.CustomizationService - **INHERITS** -> gui.customization.service._ServiceHelpersMixin (Runtime class __bases__)
- gui.customization.service.CustomizationService - **INHERITS** -> skeletons.gui.customization.ICustomizationService (Runtime class __bases__)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onSpaceCreate (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onSpaceDestroy (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onRegionHighlighted (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onSpaceMoving (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.setDOFenabled (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.fini (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.createCtx (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onVehicleChanged (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__moveHangarVehicleToCustomizationRoom (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.resetHighlighting (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onShowCustomization (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.closeCustomization (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.isRegionSelected (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onVehicleLoadFinished (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.destroyCtx (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__updateProgressionQuests (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.init (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onWindowAccessibilityChanged (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onSuspendHighlighter (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.selectRegions (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.stopHighlighter (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.highlightRegions (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationService.isOver3dScene (Runtime property descriptor)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.getHightlighter (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.getSelectionMode (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onNotifyCursorOver3dScene (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onNotifyCursorDragging (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.getAnchorParams (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.restartHighlighter (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.showCustomization (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.startHighlighter (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.setDOFparams (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__cleanupSuspendHighlighterCallback (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onSyncCompleted (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService.getCtx (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onViewStatusChanged (Runtime class dictionary)
- gui.customization.service.CustomizationService - **DECLARES_PROPERTY** -> gui.customization.service.CustomizationService.isHighlighterActive (Runtime property descriptor)
- gui.customization.service.CustomizationService - **DECLARES_METHOD** -> gui.customization.service.CustomizationService._CustomizationService__onVehicleLoadStarted (Runtime class dictionary)
- gui.customization.service.Customization - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.boundInventoryCount (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.availableForPurchaseProgressive (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.requiredToken (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.userTypeID (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization._getQuestsForToken (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.buyCount (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isRare (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getNoveltyCounter (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.mayInstall (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getBoundVehicles (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getBonusIcon (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getCurrentProgressionDataForVehicle (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getUsedProgressionLevel (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getTextureByProgressionLevel (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.isQuestsProgression (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.hasBattleEffect (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isSummer (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.texture (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getIconApplied (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getGUIEmblemID (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getLatestOpenedProgressionLevel (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.inventoryCount (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isUnlockedByToken (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.mayApply (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getSpecialArgs (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.isProgressionAutoBound (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isWinter (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.season (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.showDisabled (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isQuestInProgress (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.fullCount (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.isStyleOnly (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isDim (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isAllSeason (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getProgressionLevel (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.specialEventName (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.userType (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.isProgressive (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.rarity (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.fullInventoryCount (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getQuestsProgressionInfo (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isHiddenInUI (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.iconByProgressionLevel (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.groupID (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.itemTypeName (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getUnlockingQuests (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isNew (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.specialEventIcon (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.specialEventTag (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.itemFullTypeName (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.iconUrl (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isWide (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.id (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.isVehicleBound (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.priceGroup (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization._matchVehicleTags (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.tags (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getInstalledVehicles (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.installedCount (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.isProgressionRewindEnabled (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.isLimited (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isUnlockingExpired (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.customizationDisplayType (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.progressionConditions (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.priceGroupTags (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.bonus (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isDesert (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getMaxProgressionLevel (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.seasons (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.isEvent (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.icon (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.iconResourceByProgressionLevel (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization._compare (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getMaxProgressOnCurrentLevel (Runtime class dictionary)
- gui.customization.service.Customization - **DECLARES_PROPERTY** -> gui.customization.service.Customization.groupUserName (Runtime property descriptor)
- gui.customization.service.Customization - **DECLARES_METHOD** -> gui.customization.service.Customization.getCurrentProgressOnCurrentLevel (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.customization.service.REQ_CRITERIA - **DECLARES_METHOD** -> gui.customization.service.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.customization.service.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service.IGuiLoader - **DECLARES_PROPERTY** -> gui.customization.service.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.customization.service.IGuiLoader - **DECLARES_PROPERTY** -> gui.customization.service.IGuiLoader.scale (Runtime property descriptor)
- gui.customization.service.IGuiLoader - **DECLARES_PROPERTY** -> gui.customization.service.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.customization.service.IGuiLoader - **DECLARES_PROPERTY** -> gui.customization.service.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.customization.service.IGuiLoader - **DECLARES_PROPERTY** -> gui.customization.service.IGuiLoader.formatters (Runtime property descriptor)
- gui.customization.service.IGuiLoader - **DECLARES_METHOD** -> gui.customization.service.IGuiLoader.fini (Runtime class dictionary)
- gui.customization.service.IGuiLoader - **DECLARES_METHOD** -> gui.customization.service.IGuiLoader.init (Runtime class dictionary)
- gui.customization.service.IGuiLoader - **DECLARES_PROPERTY** -> gui.customization.service.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.customization.service.IGuiLoader - **DECLARES_PROPERTY** -> gui.customization.service.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.customization.service.IGuiLoader - **DECLARES_PROPERTY** -> gui.customization.service.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.customization.service.IGuiLoader - **DECLARES_PROPERTY** -> gui.customization.service.IGuiLoader.tutorial (Runtime property descriptor)
- gui.customization.service._ServiceItemShopMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service._ServiceItemShopMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceItemShopMixin.getTypedItemsByCDs (Runtime class dictionary)
- gui.customization.service._ServiceItemShopMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceItemShopMixin.getItems (Runtime class dictionary)
- gui.customization.service._ServiceItemShopMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceItemShopMixin.getPaints (Runtime class dictionary)
- gui.customization.service._ServiceItemShopMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceItemShopMixin.getStyles (Runtime class dictionary)
- gui.customization.service._ServiceItemShopMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceItemShopMixin.getCamouflages (Runtime class dictionary)
- gui.customization.service._ServiceItemShopMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceItemShopMixin.getItemByCD (Runtime class dictionary)
- gui.customization.service._ServiceItemShopMixin - **DECLARES_METHOD** -> gui.customization.service._ServiceItemShopMixin.getItemByID (Runtime class dictionary)
- gui.customization.service.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.customization.service - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)