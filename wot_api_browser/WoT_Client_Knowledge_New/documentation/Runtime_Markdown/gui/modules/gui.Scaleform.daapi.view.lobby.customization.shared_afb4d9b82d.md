# gui.Scaleform.daapi.view.lobby.customization.shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.shared
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:14

## Objects

### gui.Scaleform.daapi.view.lobby.customization.shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 142, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "AdditionalPurchaseGroups", 
    "Area", 
    "BigWorld", 
    "BillPopoverButtons", 
    "C11N_ITEM_TYPE_MAP", 
    "C11nId", 
    "COMMON_C11N_AUTO_INSTALL_TYPES", 
    "CameraMovementStates", 
    "Counter", 
    "CustomizationModes", 
    "CustomizationOutfit", 
    "CustomizationSlotUpdateVO", 
    "CustomizationTabs", 
    "CustomizationType", 
    "EDITABLE_STYLE_APPLY_TO_ALL_AREAS_TYPES", 
    "EDITABLE_STYLE_IRREMOVABLE_TYPES", 
    "EMPTY_ITEM_ID", 
    "EMPTY_PERSONAL_NUMBER", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS_ORDER_INDICES", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "ITEM_TYPE_TO_SLOT_TYPE", 
    "ITEM_TYPE_TO_TAB", 
    "ItemPrice", 
    "Math", 
    "Money", 
    "Outfit", 
    "OutfitInfo", 
    "ProjectionDecalComponent", 
    "ProjectionDecalFormTags", 
    "ProjectionDecalPacker", 
    "PurchaseItem", 
    "QUANTITY_LIMITED_CUSTOMIZATION_TYPES", 
    "R", 
    "REGIONS_SLOTS", 
    "RES_ICONS", 
    "SCALE_SIZE", 
    "SEASON_TYPE_TO_INFOTYPE_MAP", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SeasonType", 
    "SlotData", 
    "TYPES_ORDER", 
    "VEHICLE_CLASS_TAGS", 
    "VEHICLE_CUSTOMIZATION", 
    "VEHICLE_TAGS", 
    "VEHICLE_TYPES_ORDER", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "addPartsToOutfit", 
    "appliedToFromSlotsIds", 
    "backport", 
    "changePartsOutfit", 
    "checkSlotsFilling", 
    "code2str", 
    "correctSlot", 
    "customizationSlotIdToUid", 
    "dependency", 
    "first", 
    "fitOutfit", 
    "fitPersonalNumber", 
    "formatPersonalNumber", 
    "fromHangarVehicleToWorldCoords", 
    "fromWorldCoordsToHangarVehicle", 
    "g_currentVehicle", 
    "getAvailableRegions", 
    "getAvailableSlots", 
    "getCommonPurchaseItems", 
    "getComponentFromSlot", 
    "getCurrentVehicleAvailableRegionsMap", 
    "getCustomPurchaseItems", 
    "getEditableStyleOutfitDiff", 
    "getEditableStyleOutfitDiffComponent", 
    "getEmptyRegions", 
    "getItemAppliedCount", 
    "getItemByCompactDescr", 
    "getItemFromSlot", 
    "getItemInstalledCount", 
    "getItemInventoryCount", 
    "getItemSlotType", 
    "getItemTypesAvailableForVehicle", 
    "getMultiSlot", 
    "getNationsFilterAssetPath", 
    "getOutfitWithoutItems", 
    "getOutfitWithoutItemsNoDiff", 
    "getProgressionItemStatusText", 
    "getProjectionSlotFormfactor", 
    "getPurchaseLimit", 
    "getSlotDataFromSlot", 
    "getStylePurchaseItems", 
    "getStyledModeRequestData", 
    "getSuitableText", 
    "getUnsuitableDependentData", 
    "icons", 
    "int2roman", 
    "isC11nEnabled", 
    "isCodeValid", 
    "isItemLimitReached", 
    "isItemUsedUp", 
    "isItemsQuantityLimitReached", 
    "isPurchaseItemLocked", 
    "isSlotFilled", 
    "isSlotLocked", 
    "isStatTrackerTabEnabled", 
    "isStyleEditedForCurrentVehicle", 
    "logging", 
    "makeVehiclesShortNamesString", 
    "namedtuple", 
    "nations", 
    "parseIntCompactDescr", 
    "remove3DStyleIncompatibleCommonItems", 
    "removeItemFromEditableStyle", 
    "removeItemsFromOutfit", 
    "removePartsFromOutfit", 
    "removeUncommonItems", 
    "removeUnselectedItemsFromEditableStyle", 
    "resetC11nItemsNovelty", 
    "struct", 
    "text_styles", 
    "typing", 
    "vehicleHasSlot", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.AdditionalPurchaseGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STYLES_GROUP_ID", 
    "UNASSIGNED_GROUP_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Area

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

### gui.Scaleform.daapi.view.lobby.customization.shared.BillPopoverButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CUSTOMIZATION_CLEAR", 
    "CUSTOMIZATION_CLEAR_LOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId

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

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11nId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11nId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CameraMovementStates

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

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationModes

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

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit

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

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.applyAreaBitmaskToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.applyDiff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.countComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.dismountComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.dismountUnsuitableComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, oldVehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.empty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getGunInsignias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getInvisibilityCamouflageId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.makeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.removeComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.shrinkAreaBitmask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.slotIdToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.wipe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationTabs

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

### gui.Scaleform.daapi.view.lobby.customization.shared.EMPTY_ITEM_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22222

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.EMPTY_PERSONAL_NUMBER

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace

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

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit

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

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._Outfit__getTypeRegions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._construct

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.containers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.customizationDisplayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.has

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.hull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.invalidateItemsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.itemsCounter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.itemsFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.misc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.originalCustomizationDisplayType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.patch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.progressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.removeStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.slots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.slotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OutfitInfo(original, modified)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modified", 
    "original"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OutfitInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OutfitInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo.modified

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo.original

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "customType", 
    "doubleSided", 
    "fields", 
    "id", 
    "isFilled", 
    "isMirroredHorizontally", 
    "isMirroredVertically", 
    "matchingTag", 
    "options", 
    "position", 
    "preview", 
    "progressionLevel", 
    "rotation", 
    "scale", 
    "scaleFactorId", 
    "showOn", 
    "slotId", 
    "tags", 
    "tintColor"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isMirroredHorizontally

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isMirroredVertically

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.matchingTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalFormTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STYLED_SLOT_ID", 
    "getRawComponent", 
    "invalidate", 
    "pack", 
    "removePreview", 
    "unpack"
  ], 
  "bases": [
    "vehicle_outfit.packers.CustomizationPacker"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.getRawComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, slot, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "areaID", 
    "component", 
    "getOrderKey", 
    "group", 
    "isEdited", 
    "isFromInventory", 
    "item", 
    "locked", 
    "price", 
    "progressionLevel", 
    "regionIdx", 
    "selected", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem.getOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.R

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

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.SLOT_DEFAULT_ALLOWED_MODEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType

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

### gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11427, 
  "attribute_names": [
    "ATTACHMENT_AERIAL_ADVANCE", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING_DESCRIPTION", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_245_BP21_GB_RADAR", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_246_BP21_GB_TYPEF", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_247_BP21_GB_MARKI", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_248_BP21_GB_MARKV", 
    "ATTACHMENT_AIR_DEFENSE_SUITE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_250_BP21_J_SEARCHLIGHT", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_251_BP21_J_CANNON", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_252_BP21_J_WIRE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_253_BP21_J_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_100_WT_ELECTRICPARTS", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_101_WT_CONTAINER", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_102_WT_MILITARYBATTERIES", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_98_WT_CAMERA", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_214_LS_OPTICALDEVICE", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_215_LS_MACHINEGUNN", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_217_LS_BARRELS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_218_LS_WINCH", 
    "ATTACHMENT_ANOMALY_ARMORY", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_46_LS_TV_01", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_47_LS_TV_02", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_48_LS_BARBED_WIRE", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_49_LS_ROAD_SIGNS", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_50_LS_MIRIUM_COLLECTOR", 
    "ATTACHMENT_ANTIQUE_ODDITIES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_26_MYSTIC_MIRROR", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_27_MYSTIC_MYSTICAL_THINGS", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_28_MYSTIC_MONKEY", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_29_MYSTIC_SUITCASES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_30_MYSTIC_TELESCOPE", 
    "ATTACHMENT_ARMIESA", 
    "ATTACHMENT_ARMIESA_CUS_133_ARMIESA_MILITARYSTUFF", 
    "ATTACHMENT_ARMIESA_CUS_135_ARMIESA_PROJECTOR", 
    "ATTACHMENT_ARMIESA_CUS_57_ARMIESA_MACHINEGUN", 
    "ATTACHMENT_ARMIESA_CUS_58_ARMIESA_AMMOCRATES", 
    "ATTACHMENT_ARMIESA_CUS_60_ARMIESA_BAZOOKA", 
    "ATTACHMENT_AVIATION", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR_DESCRIPTION", 
    "ATTACHMENT_AVIATION_CUS_124_AVIATION_CAMERA", 
    "ATTACHMENT_AVIATION_CUS_125_AVIATION_BOMB", 
    "ATTACHMENT_AVIATION_CUS_126_AVIATION_TURRET", 
    "ATTACHMENT_AVIATION_CUS_127_AVIATION_PROPELLERS", 
    "ATTACHMENT_BENEDICTS_GADGETS", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_146_CS_RADAR", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_147_CS_ENIGMAMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_148_CS_RECORDINGEQUIPMENT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_149_CS_TURINGMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_37_FGM_PROJECTOR", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_38_FGM_LUGGAGE", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_39_FGM_FILTERUNIT", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_40_FGM_WINCH", 
    "ATTACHMENT_BIRTHDAY_BASH", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT_DESCRIPTION", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_104_A15_DEER_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_105_A15_SAFE", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_106_A15_CINEMA_SET", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_107_A15_TANK_BUILDER_SET", 
    "ATTACHMENT_CARNIVAL_CURIOUS", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_204_JACK_IN_THE_BOX", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_205_CIRCUS_CANNON", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_206_BUMPER_CAR", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_207_CAROUSEL_HORSE", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_208_SHOOTING_GALLERY", 
    "ATTACHMENT_CELESTIAL", 
    "ATTACHMENT_CELESTIAL_CUS_108_CELESTIAL_BANNER", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_CUS_110_CELESTIAL_CANNON", 
    "ATTACHMENT_CELESTIAL_CUS_111_CELESTIAL_CHEST", 
    "ATTACHMENT_CELESTIAL_CUS_112_CELESTIAL_XUNLEICHONG", 
    "ATTACHMENT_CELESTIAL_FLAME", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_170_LUNAR_HORSE", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_172_LUNAR_DRUMS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_173_LUNAR_DRAGON", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_174_LUNAR_TREE", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA_DESCRIPTION", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_230_CHALLENGES_TROPHY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_231_CHALLENGES_BREACH", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_232_CHALLENGES_ORDER", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_233_CHALLENGES_ARMOR", 
    "ATTACHMENT_COVERT_OPERATIONS", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR_DESCRIPTION", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_280_PM3_LASER", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_281_PM3_RIFLE", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_282_PM3_ATGW", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_283_PM3_M47", 
    "ATTACHMENT_DARK_TOWER_TROPHIES", 
    "ATTACHMENT_DARK_TOWER_TROPHIES_CUS_290_HW_MAGNETICHARPOON", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD_DESCRIPTION", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_310_DOOM_ORNAMENT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_311_CHAINGUN", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_312_DEMON_DISPOSAL_KIT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_313_MARINES_STASH", 
    "ATTACHMENT_DRAGON_VANGUARD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD_DESCRIPTION", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_13_ASIA_SHIELD_WITH_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_14_ASIA_DRAGON_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_15_ASIA_ARROW_THROWER", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_16_ASIA_BATTERING_RAM", 
    "ATTACHMENT_ECHOES_FROM_BEYOND", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_41_FGM_PHOTOGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_42_FGM_MACHINEGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_43_FGM_CANISTERS", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_44_FGM_MIRIUMCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER_DESCRIPTION", 
    "ATTACHMENT_ENGINEERS_INVENTIONS", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_93_WT_PROJECTOR", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_94_WT_ELECTRICGUN", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_95_WT_BATTERIES", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_96_WT_COPPERDEVICE", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER_DESCRIPTION", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_239_JM_CAMERA", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_240_JM_GRAMOPHONE", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_241_JM_SPORTINVENTORY", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_242_JM_LIGHTING", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_243_JM_BBQ", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_243_JM_BBQ_DESCRIPTION", 
    "ATTACHMENT_FESTIVE_FIREPOWER", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_128_REVELRY_WREATH", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_129_REVELRY_GNOME", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_130_REVELRY_SLEIGH", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_131_REVELRY_STOCKINGS", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_132_REVELRY_GINGERBREADMEN", 
    "ATTACHMENT_FIELD_OPERATIONS", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_72_OTG_PROJECTOR", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_73_OTG_MACHINEGUN", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_74_OTG_AMMUNITIONBOXES", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_75_OTG_BARRELS", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_76_OTG_CANISTERS", 
    "ATTACHMENT_FIELD_SALVAGE", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_234_LS_ANTENNA", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_235_LS_ARMORPLATE", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_236_LS_REINFORCEDFLASHLIGHT", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_237_LS_SMALLTURRET", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_238_LS_TROPHYWHEELS", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_289_HW_SPIDERSPOTLIGHT", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_291_HW_SPAREBATTERIES", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_292_HW_POWERCOLLECTOR", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_293_HW_SPIDERMINES", 
    "ATTACHMENT_FIGHT_LIKE_HELL", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_304_BP21_DEMON", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_304_BP21_DEMON_DESCRIPTION", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_305_BP21_GUN", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_306_BP21_ROCKETLAUNCHER", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_307_BP21_STUFF", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_308_BP21_ARMOR", 
    "ATTACHMENT_FIRE_HORSE_GEAR", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_118_BIKER_HEADLIGHT", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_119_BIKER_MACHINEGUN", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_120_BIKER_ENGINE", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_121_BIKER_BIKE", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_121_BIKER_BIKE_DESCRIPTION", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_122_BIKER_BAGS", 
    "ATTACHMENT_FOOTBALL_FEVER", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_219_FB26_BALL", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_219_FB26_BALL_DESCRIPTION", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_220_FB26_REFEREE", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_221_FB26_FOOTBALLER", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_222_FB26_FAN", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_223_FB26_TEAM", 
    "ATTACHMENT_FROZEN_FRONTIER", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_274_POLAR_LIGHTS", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_275_POLAR_ANEMOMETER", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_275_POLAR_ANEMOMETER_DESCRIPTION", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_276_POLAR_SLEDGE", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_277_POLAR_DRILL", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_278_POLAR_EQUIPMENT", 
    "ATTACHMENT_GENERAL", 
    "ATTACHMENT_GUNSLOT", 
    "ATTACHMENT_GUNSLOT_A179_GUNSLEEVE_ROCK", 
    "ATTACHMENT_GUNSLOT_A182_GUNSLEEVE_BULLY", 
    "ATTACHMENT_GUNSLOT_A183_GUNSLEEVE_ARROWHEAD", 
    "ATTACHMENT_GUNSLOT_A191_GUNSLEEVE_REDHOT", 
    "ATTACHMENT_GUNSLOT_A195_GUNSLEEVE_QUICKDRAW", 
    "ATTACHMENT_GUNSLOT_CH67_GUNSLEEVE_THUNDER", 
    "ATTACHMENT_GUNSLOT_CH70_GUNSLEEVE_FIREGOD", 
    "ATTACHMENT_GUNSLOT_CH71_GUNSLEEVE_INESCAPABLE", 
    "ATTACHMENT_GUNSLOT_CZ46_GUNSLEEVE_DARING", 
    "ATTACHMENT_GUNSLOT_F135_GUNSLEEVE_WOODPECKER", 
    "ATTACHMENT_GUNSLOT_F136_GUNSLEEVE_BEAST", 
    "ATTACHMENT_GUNSLOT_F143_GUNSLEEVE_ARDENTSOUL", 
    "ATTACHMENT_GUNSLOT_G185_GUNSLEEVE_HAUNTING", 
    "ATTACHMENT_GUNSLOT_G187_GUNSLEEVE_FORTRESS", 
    "ATTACHMENT_GUNSLOT_G188_GUNSLEEVE_GHOST", 
    "ATTACHMENT_GUNSLOT_G189_GUNSLEEVE_KILLSHOT", 
    "ATTACHMENT_GUNSLOT_G197_GUNSLEEVE_DOPPELGANGER", 
    "ATTACHMENT_GUNSLOT_GB147_GUNSLEEVE_CONCUSSION", 
    "ATTACHMENT_GUNSLOT_GB152_GUNSLEEVE_CENTIPEDE", 
    "ATTACHMENT_GUNSLOT_GB158_GUNSLEEVE_SLIPSTREAM", 
    "ATTACHMENT_GUNSLOT_IT43_GUNSLEEVE_AMBUSH", 
    "ATTACHMENT_GUNSLOT_J52_GUNSLEEVE_TEMPERED", 
    "ATTACHMENT_GUNSLOT_J53_GUNSLEEVE_SKYFIRE", 
    "ATTACHMENT_GUNSLOT_PL37_GUNSLEEVE_KNIGHT", 
    "ATTACHMENT_GUNSLOT_R228_GUNSLEEVE_MAUL", 
    "ATTACHMENT_GUNSLOT_R230_GUNSLEEVE_UNSTOPPABLE", 
    "ATTACHMENT_GUNSLOT_S36_GUNSLEEVE_NIGHTMARE", 
    "ATTACHMENT_GUNSLOT_S41_GUNSLEEVE_FORESTNYMPH", 
    "ATTACHMENT_GUNSLOT_SHORTDESCRIPTIONSPECIAL", 
    "ATTACHMENT_HEAVY_ORDNANCE", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_113_HISTORICAL_M129", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_113_HISTORICAL_M129_DESCRIPTION", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_114_HISTORICAL_MK18", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_115_HISTORICAL_AIRCRAFTCANNON", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_116_HISTORICAL_ROCKETLAUNCHER", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_117_HISTORICAL_CREWSTUFF", 
    "ATTACHMENT_IRON_FURY", 
    "ATTACHMENT_IRON_FURY_CUS_01_BRUTAL_FLAMETHROWER", 
    "ATTACHMENT_IRON_FURY_CUS_02_BRUTAL_AMMUNITION_BOXES", 
    "ATTACHMENT_IRON_FURY_CUS_03_BRUTAL_NIGHT_VISION_DEVICE", 
    "ATTACHMENT_IRON_FURY_CUS_04_BRUTAL_MACHINE_GUN", 
    "ATTACHMENT_IRON_FURY_CUS_04_BRUTAL_MACHINE_GUN_DESCRIPTION", 
    "ATTACHMENT_IRON_FURY_CUS_25_BRUTAL_RECOILLESS_RIFLE", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_209_OB_LANTERN", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_210_OB_GONG", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_211_OB_PONYAGA", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_212_OB_REDHAREARMOR", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_213_OB_LAMELLARARMOR", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_213_OB_LAMELLARARMOR_DESCRIPTION", 
    "ATTACHMENT_LIONHEART_RECON", 
    "ATTACHMENT_LIONHEART_RECON_CUS_05_SCOUT_RADAR_DISPLAY", 
    "ATTACHMENT_LIONHEART_RECON_CUS_06_SCOUT_RADAR", 
    "ATTACHMENT_LIONHEART_RECON_CUS_07_SCOUT_MOTOBIKE", 
    "ATTACHMENT_LIONHEART_RECON_CUS_08_SCOUT_MANUAL_ROCKET", 
    "ATTACHMENT_LIONHEART_RECON_CUS_09_SCOUT_ROCKET_SYSTEM", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_180_BP19_TAXISIGN", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_181_BP19_TOMMYGUN", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_182_BP19_BARSIGN", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_182_BP19_BARSIGN_DESCRIPTION", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_183_BP19_MISSIONKIT", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_184_BP19_RACINGKIT", 
    "ATTACHMENT_NIGHT_RAID", 
    "ATTACHMENT_NIGHT_RAID_CUS_51_ARMIESG_FLAMETHROWER", 
    "ATTACHMENT_NIGHT_RAID_CUS_53_ARMIESG_PROJECTOR", 
    "ATTACHMENT_NIGHT_RAID_CUS_54_ARMIESG_OPTICALGUN", 
    "ATTACHMENT_NIGHT_RAID_CUS_55_ARMIESG_GUNSKIT", 
    "ATTACHMENT_NIGHT_RAID_CUS_77_ARMIESG_MG08", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_299_RETRO_TV", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_299_RETRO_TV_DESCRIPTION", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_300_RETRO_CONSOLE", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_301_RETRO_LAN", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_302_RETRO_SHELF", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_303_RETRO_PARTY", 
    "ATTACHMENT_OCEANIC_SENTINEL", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_10_MARINE_HARPOON", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_11_MARINE_SHARK", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_11_MARINE_SHARK_DESCRIPTION", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_17_MARINE_MINE", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_18_MARINE_PERISCOPE", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_19_MARINE_ANCHOR", 
    "ATTACHMENT_POWER_SURGE", 
    "ATTACHMENT_POWER_SURGE_CUS_264_WT_RANGEFINDER", 
    "ATTACHMENT_POWER_SURGE_CUS_265_WT_GUN", 
    "ATTACHMENT_POWER_SURGE_CUS_266_WT_BATTERY", 
    "ATTACHMENT_POWER_SURGE_CUS_267_WT_TRAP", 
    "ATTACHMENT_POWER_SURGE_CUS_267_WT_TRAP_DESCRIPTION", 
    "ATTACHMENT_POWER_SURGE_CUS_268_WT_GENERATOR", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_190_ARMIESA_SIGNALLAMP", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_191_ARMIESA_BROWNINGM1917", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_192_ARMIESA_JERRYCANS", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_193_ARMIESA_AIRBORNESET", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_59_ARMIESA_FIELDGEAR", 
    "ATTACHMENT_RELICS_OF_MEISHAN", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_284_FCN_TOTEM", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_284_FCN_TOTEM_DESCRIPTION", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_285_FCN_HELMET", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_286_FCN_EQUIPMENTLI", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_287_FCN_EQUIPMENTYAO", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_288_FCN_EQUIPMENTGUO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getElementBonusDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSeasonSelectedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetVehPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, elementType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getShortBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.shared._logger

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

### gui.Scaleform.daapi.view.lobby.customization.shared.appliedToFromSlotsIds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotsIds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.changePartsOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (season, outfit, intCD, removeIntCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.checkSlotsFilling

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.code2str

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.customizationSlotIdToUid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.fitOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, availableRegionsMap)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.fitPersonalNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number, digitsCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.formatPersonalNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number, digitsCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.fromHangarVehicleToWorldCoords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hangarVehicleCoords)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.shared.fromWorldCoordsToHangarVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (worldCoords)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.shared.getAvailableRegions

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getComponentFromSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getCurrentVehicleAvailableRegionsMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getEditableStyleOutfitDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, baseOutfit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.getEmptyRegions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getItemAppliedCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, outfits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getItemByCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getItemSlotType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getItemTypesAvailableForVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getMultiSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getNationsFilterAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getProgressionItemStatusText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getPurchaseLimit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getSlotDataFromSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getStyledModeRequestData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.getSuitableText

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.getUnsuitableDependentData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isC11nEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isItemLimitReached

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isItemsQuantityLimitReached

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isPurchaseItemLocked

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, style)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isSlotFilled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isSlotLocked

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isStatTrackerTabEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.isStyleEditedForCurrentVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfits, style)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.removeItemFromEditableStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.removePartsFromOutfit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.removeUncommonItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.removeUnselectedItemsFromEditableStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modifiedOutfits, baseOutfits, purchaseItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.shared.resetC11nItemsNovelty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.vehicleHasSlot

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.shared.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared.BillPopoverButtons - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared - **IMPORTS** -> struct (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared.AdditionalPurchaseGroups - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.removeComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.countComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.removeComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.wipe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.applyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.empty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationOutfit.getDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.PurchaseItem.getOrderKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo.modified (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo.original (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.OutfitInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.shared.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker - **INHERITS** -> vehicle_outfit.packers.CustomizationPacker (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.getRawComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.removePreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.unpack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalPacker.pack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **INHERITS** -> gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setSerialNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.misc (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.diff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.slots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.id (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.style (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._validateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._construct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.removePreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.vehicleCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.has (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.containers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.itemsCounter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.hull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.modelsSet (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.progressionLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.serialNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.patch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.adjust (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.removeStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.slotsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.isEqual (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.discard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.itemsFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Outfit - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Outfit.pack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.defPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.ProjectionDecalFormTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.SlotData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.SlotData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.SlotData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.isEqual (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.SlotData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.diff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.SlotData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.SlotData.weakDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO.slotId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO.itemIntCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationSlotUpdateVO.uid (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Counter.elements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Counter.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Counter.most_common (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Counter.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Counter.subtract (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Counter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Counter.fromkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.shared.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.shared - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.shared.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)