# gui.shared.gui_items.customization.c11n_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/gui.shared.gui_items.customization.c11n_items
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:35

## Objects

### gui.shared.gui_items.customization.c11n_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/customization/c11n_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 110, 
  "attribute_names": [
    "Area", 
    "Attachment", 
    "Camouflage", 
    "ConcealmentBonus", 
    "Customization", 
    "CustomizationType", 
    "Decal", 
    "EDITABLE_STYLE_APPLY_TO_ALL_AREAS_TYPES", 
    "EDITING_STYLE_REASONS", 
    "EditingStyleReason", 
    "Emblem", 
    "FittingItem", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "ITEM_PRICE_EMPTY", 
    "ImageOptions", 
    "Inscription", 
    "Insignia", 
    "ItemPrice", 
    "ItemTags", 
    "Math", 
    "Modification", 
    "Money", 
    "Outfit", 
    "Paint", 
    "PersonalNumber", 
    "ProjectionDecal", 
    "ProjectionDecalFormTags", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RentalInfoProvider", 
    "ResMgr", 
    "STYLE_GROUP_ID_TO_GROUP_NAME_MAP", 
    "SeasonType", 
    "Sequence", 
    "SpecialEvents", 
    "StatTracker", 
    "StatTrackerStatistic", 
    "Style", 
    "UNBOUND_VEH_KEY", 
    "VEHICLE_CUSTOMIZATION", 
    "VehicleDescr", 
    "_CAMO_ICON_TEMPLATE", 
    "_CAMO_ICON_URL", 
    "_CAMO_SWATCH_BACKGROUND", 
    "_CAMO_SWATCH_HEIGHT", 
    "_CAMO_SWATCH_WIDTH", 
    "_PERSONAL_NUM_ICON_TEMPLATE", 
    "_PERSONAL_NUM_ICON_URL", 
    "_PN_SWATCH_HEIGHT", 
    "_PN_SWATCH_WIDTH", 
    "_PREVIEW_ICON_INNER_SIZE", 
    "_PREVIEW_ICON_INNER_SIZE_DEFAULT", 
    "_PREVIEW_ICON_SIZE", 
    "_PREVIEW_ICON_TEMPLATE", 
    "_PREVIEW_ICON_URL", 
    "_PROGRESSION_LEVEL_CONDITION_INDEX", 
    "_STYLE_GROUP_ID_TO_FULL_GROUP_NAME_MAP", 
    "_STYLE_GROUP_ID_TO_GROUP_NAME_MAP", 
    "_TEXTURES_PATH", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "camoIconTemplate", 
    "camoIconUrl", 
    "cc", 
    "cmp", 
    "createNationalEmblemComponents", 
    "deepcopy", 
    "dependency", 
    "directionByTag", 
    "emptyComponent", 
    "first", 
    "g_currentVehicle", 
    "getAvailableRegions", 
    "getGroupFullNameResourceID", 
    "getImageResourceFromPath", 
    "getStatTrackersVehicleStats", 
    "getStyleGroupNameResourceID", 
    "getTextureLinkByID", 
    "getTexturePath", 
    "isEditedStyle", 
    "iteritems", 
    "lfilter", 
    "listvalues", 
    "logging", 
    "makeIntCompactDescrByID", 
    "os", 
    "parseCompDescr", 
    "parseOutfitDescr", 
    "personalNumIconTemplate", 
    "personalNumIconUrl", 
    "previewTemplate", 
    "previewUrl", 
    "range", 
    "typing", 
    "urlencode", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Camouflage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "getIconApplied", 
    "getSpecialArgs", 
    "icon", 
    "iconUrl", 
    "imageOptions", 
    "isFullRGB", 
    "palettes", 
    "rotation", 
    "scales", 
    "tiling", 
    "tilingSettings"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.getIconApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.getSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.iconUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.imageOptions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.isFullRGB

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.palettes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.rotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.scales

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.tiling

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.Camouflage.tilingSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Camouflage"
}

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_camouflageId", 
    "_season", 
    "description", 
    "getFormattedValue", 
    "getValue", 
    "icon", 
    "iconBig", 
    "iconSmall", 
    "shortUserName", 
    "userName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.iconBig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ConcealmentBonus"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Decal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "canBeMirrored"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Decal.canBeMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Decal"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService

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

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Graphics and Rendering

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Graphics and Rendering

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.ICustomizationService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache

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

### gui.shared.gui_items.customization.c11n_items.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.gui_items.customization.c11n_items.Inscription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isWide"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Decal"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Inscription.isWide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Inscription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Modification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "effects", 
    "isWide", 
    "modValue", 
    "useNewWear"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Modification.effects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Modification"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Modification.isWide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Modification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Modification.modValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Modification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Modification.useNewWear

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Modification"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit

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

### gui.shared.gui_items.customization.c11n_items.Outfit._Outfit__getTypeRegions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit._construct

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit._validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Security and Validation

### gui.shared.gui_items.customization.c11n_items.Outfit.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.shared.gui_items.customization.c11n_items.Outfit.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.containers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.customizationDisplayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.shared.gui_items.customization.c11n_items.Outfit.has

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.hull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Security and Validation

### gui.shared.gui_items.customization.c11n_items.Outfit.invalidateItemsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.itemsCounter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.itemsFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.misc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.originalCustomizationDisplayType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.patch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.progressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.Outfit.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.removeStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.setContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.setProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.Outfit.setSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.slots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.slotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Outfit.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.shared.gui_items.customization.c11n_items.Outfit.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Outfit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.Paint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "color", 
    "gloss", 
    "metallic"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Paint.color

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Paint"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Paint.gloss

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Paint"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Paint.metallic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Paint"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.PersonalNumber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "digitsCount", 
    "fontInfo", 
    "getIconApplied", 
    "isMirrored", 
    "isWide", 
    "itemFullTypeName", 
    "numberIcon", 
    "numberIconUrl", 
    "previewTexture"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.digitsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.fontInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.getIconApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.isWide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.itemFullTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.numberIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.numberIconUrl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.PersonalNumber.previewTexture

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.PersonalNumber"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.shared.gui_items.customization.c11n_items.ProjectionDecalFormTags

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, User Interface

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, User Interface

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** User Interface, Equipment and Consumables, File System and Packages, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.SeasonType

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

### gui.shared.gui_items.customization.c11n_items.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.SeasonType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.StatTrackerStatistic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "KILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_Style__createOutfit", 
    "_Style__dependenciesByIntCD", 
    "_Style__outfits", 
    "_Style__serialNumber", 
    "_changableTypes", 
    "_itemsCache", 
    "alternateItems", 
    "canBeEditedForVehicle", 
    "changeableSlotTypes", 
    "getAdditionalOutfit", 
    "getAlteredOutfit", 
    "getAlternateItem", 
    "getDependenciesIntCDs", 
    "getDescription", 
    "getOutfit", 
    "getRentInfo", 
    "getUpgradePrice", 
    "iconByProgressionLevel", 
    "iconUrlByProgressionLevel", 
    "is3D", 
    "isEditable", 
    "isEditedForVehicle", 
    "isInstallableOnVehicle", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionPurchasable", 
    "isProgressionRequired", 
    "isProgressionRequiredCanBeEdited", 
    "isProgressive", 
    "isRentable", 
    "isRented", 
    "isWide", 
    "isWithSerialNumber", 
    "maxProgressionLevel", 
    "modelsSet", 
    "rentCount", 
    "serialNumber", 
    "userType", 
    "userTypeID"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style._Style__createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.alternateItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.canBeEditedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.Style.changeableSlotTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.getAdditionalOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, season, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.getAlteredOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.getAlternateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.getDependenciesIntCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.getOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.getUpgradePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentLvl, targetLvl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.iconByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.Style.iconUrlByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.Style.is3D

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.isEditable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.isEditedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.Style.isInstallableOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.Style.isItemInstallable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.isLockedOnVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.Style.isProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.Style.isProgressionPurchasable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressionLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.Style.isProgressionRequired

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.Style.isProgressionRequiredCanBeEdited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.Style.isProgressive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.isWide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.isWithSerialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.maxProgressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.customization.c11n_items.Style.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.rentCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.Style.userTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.customization.c11n_items.Style"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items._CAMO_SWATCH_HEIGHT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

128

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items._PERSONAL_NUM_ICON_URL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pnum://{texture}?{params}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items._PREVIEW_ICON_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

img://preview_icon,{width},{height},{innerWidth},{innerHeight},"{texture}"

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items._logger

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

### gui.shared.gui_items.customization.c11n_items.camoIconUrl

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.createNationalEmblemComponents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.directionByTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.emptyComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.getImageResourceFromPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.getStatTrackersVehicleStats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.customization.c11n_items.getStyleGroupNameResourceID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.shared.gui_items.customization.c11n_items.getTexturePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, size, name, extension)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.isEditedStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.gui_items.customization.c11n_items.parseOutfitDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfitDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.is3D (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.serialNumber (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.isEditable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.userTypeID (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.isEditedForVehicle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.isRentable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.getDescription (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.isLockedOnVehicle (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.userType (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.changeableSlotTypes (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style._Style__createOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.getUpgradePrice (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.getAlteredOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.getDependenciesIntCDs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.isInstallableOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.canBeEditedForVehicle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.getAdditionalOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.isRented (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.getRentInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.rentCount (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.isProgressionRequiredCanBeEdited (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.isWithSerialNumber (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.modelsSet (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.isItemInstallable (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.isProgressionPurchasable (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.maxProgressionLevel (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.isProgression (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.getAlternateItem (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.getOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.isProgressive (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.alternateItems (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Style.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Style.isProgressionRequired (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Paint - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Paint - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Paint.color (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Paint - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Paint.gloss (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Paint - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Paint.metallic (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Decal - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Decal - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Decal.canBeMirrored (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Modification - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Modification - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Modification.effects (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Modification - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Modification.useNewWear (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Modification - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Modification.modValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Modification - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Modification.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.userName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.getFormattedValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.description (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.iconBig (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.getValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ConcealmentBonus - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ConcealmentBonus.icon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.SeasonType - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecalFormTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.start (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.stop (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.init (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.clear (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.update (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **INHERITS** -> gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.setContainer (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.invalidate (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.setSerialNumber (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.misc (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.diff (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.slots (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.id (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.style (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit._validateVehicle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit._construct (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.turret (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.getContainer (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.isEmpty (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.removePreview (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.vehicleCD (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.has (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.containers (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.itemsCounter (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.hull (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.chassis (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.modelsSet (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.copy (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.progressionLevel (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.items (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.clear (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.serialNumber (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.gun (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.patch (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.adjust (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.removeStyle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.slotsData (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.isEqual (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.discard (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.itemsFull (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Outfit.pack (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items - **IMPORTS** -> items.components.c11n_components (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.buyItems (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.fini (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.createCtx (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getStyles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.init (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getPaints (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItems (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCtx (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ICustomizationService - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ICustomizationService.sellItem (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Camouflage.tilingSettings (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Camouflage.getSpecialArgs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Camouflage.isFullRGB (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Camouflage.scales (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Camouflage.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Camouflage.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Camouflage.imageOptions (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Camouflage.palettes (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Camouflage.rotation (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Camouflage.tiling (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Camouflage.icon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.PersonalNumber.itemFullTypeName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.PersonalNumber.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.PersonalNumber.previewTexture (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.PersonalNumber.isMirrored (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.PersonalNumber.fontInfo (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.PersonalNumber.digitsCount (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.PersonalNumber.numberIconUrl (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.PersonalNumber.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.PersonalNumber - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.PersonalNumber.numberIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.StatTrackerStatistic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Inscription - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Inscription - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Inscription.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.TARGETS (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Sequence - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Sequence - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Sequence.sequenceName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Attachment - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.sequenceId (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.hangarModelName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Attachment.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.previewTexture (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.crashModelName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.scalable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Attachment.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Attachment.hasSlot (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.attachmentLogic (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.leftModelName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.size (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.rotatable (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.modelName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.texture (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.scaleFactorId (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.rightModelName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Attachment.applyType (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider - **INHERITS** -> gui.shared.gui_items.fitting_item.RentalInfoProvider (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getLastCycleRentInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RentalInfoProvider._getSeasonExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RentalInfoProvider._getLastFutureCycleRentInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.canRentRenewForSeason (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getExpiryState (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getRentalPeriodInCycles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getTimeLeft (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.RentalInfoProvider.getActiveSeasonRent (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.shared.gui_items.customization.c11n_items.Emblem - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.ItemTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.SpecialEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.formfactor (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal._ProjectionDecal__getPreviewParams (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.direction (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.scaleFactorId (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal._ProjectionDecal__getPreviewIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.canBeMirroredOnlyVertically (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.canBeMirroredHorizontally (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIcon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconRes (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.icon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.canBeMirroredVertically (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal._matchVehicleTags (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.previewIconResByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.ProjectionDecal.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Insignia - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Insignia - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Insignia.atlas (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Insignia - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Insignia.alphabet (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Insignia - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Insignia.canBeMirrored (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items.EDITING_STYLE_REASONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.get (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.items (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Money - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items.StatTracker - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Attachment (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.StatTracker - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.StatTracker.trackedStatistic (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.StatTracker - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.StatTracker.getStatValue (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.StatTracker - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.StatTracker.hasSlot (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.customization.c11n_items.EditingStyleReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Customization - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.boundInventoryCount (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.availableForPurchaseProgressive (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.requiredToken (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.userTypeID (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization._getQuestsForToken (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.buyCount (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isRare (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getBoundVehicles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getCurrentProgressionDataForVehicle (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getUsedProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getTextureByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.isQuestsProgression (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.hasBattleEffect (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isSummer (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.texture (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getLatestOpenedProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isUnlockedByToken (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.mayApply (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getSpecialArgs (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.isProgressionAutoBound (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isWinter (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.season (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.showDisabled (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isQuestInProgress (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.fullCount (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.isStyleOnly (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isDim (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isAllSeason (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.specialEventName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.userType (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.isProgressive (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.rarity (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.fullInventoryCount (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getQuestsProgressionInfo (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isHiddenInUI (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.groupID (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getUnlockingQuests (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isNew (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.specialEventIcon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.specialEventTag (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.itemFullTypeName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isWide (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.id (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.isVehicleBound (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.priceGroup (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization._matchVehicleTags (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.tags (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.installedCount (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.isProgressionRewindEnabled (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.isLimited (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isUnlockingExpired (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.customizationDisplayType (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.progressionConditions (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.priceGroupTags (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.bonus (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isDesert (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getMaxProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.seasons (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.isEvent (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.icon (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.iconResourceByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization._compare (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getMaxProgressOnCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.Customization.groupUserName (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.Customization.getCurrentProgressOnCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.customization.c11n_items.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.customization.c11n_items.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.customization.c11n_items.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.customization.c11n_items.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.customization.c11n_items - **IMPORTS** -> os (Runtime module namespace reference)