# gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover
- **Objects:** 97
- **Updated:** 2026-12-02 11:01:13

## Objects

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/editable_style_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "C11N_ITEM_TYPE_MAP", 
    "C11nId", 
    "C11nPopoverItemData", 
    "CustomizationEditedKitPopoverMeta", 
    "CustomizationModes", 
    "CustomizationType", 
    "EDITABLE_STYLE_IRREMOVABLE_TYPES", 
    "EditableStylePopover", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "ITEM_TYPE_TO_SLOT_TYPE", 
    "POPOVER_SEASONS_ORDER", 
    "R", 
    "SEASONS_ORDER", 
    "SEASON_TYPE_TO_NAME", 
    "SeasonType", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "fitOutfit", 
    "g_currentVehicle", 
    "getCurrentVehicleAvailableRegionsMap", 
    "getItemPricesVO", 
    "getItemSlotType", 
    "isStyleEditedForCurrentVehicle", 
    "makeHtmlString", 
    "orderKey", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11nId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11nId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nPopoverItemData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "isBase", 
    "isFromInventory", 
    "isRemovable", 
    "isRemoved", 
    "item", 
    "season", 
    "slotsIds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_setDefaultButtonEnabledS", 
    "as_setHeaderS", 
    "as_setItemsS", 
    "as_showClearMessageS", 
    "remove", 
    "removeAll", 
    "setToDefault"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.as_setDefaultButtonEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.as_setHeaderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.as_setItemsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.as_showClearMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, itemsList, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.removeAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.setToDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationModes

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationType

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_EditableStylePopover__buildList", 
    "_EditableStylePopover__getBaseOutfit", 
    "_EditableStylePopover__getSeasonGroupVO", 
    "_EditableStylePopover__getSeasonItemsData", 
    "_EditableStylePopover__makeItemDataVO", 
    "_EditableStylePopover__service", 
    "_EditableStylePopover__setClearMessage", 
    "_EditableStylePopover__setHeader", 
    "_EditableStylePopover__update", 
    "_EditableStylePopover__updateClearStyleButton", 
    "_dispose", 
    "_populate", 
    "onWindowClose", 
    "remove", 
    "removeAll", 
    "setToDefault"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationEditedKitPopoverMeta.CustomizationEditedKitPopoverMeta"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__getBaseOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__getSeasonGroupVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__getSeasonItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, purchaseItems, availableRegionsMap, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__makeItemDataVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__setClearMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__setHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__updateClearStyleButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, slotIds, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover.removeAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover.setToDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.GUI_ITEM_TYPE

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.R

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

**Additional Topics:** Vehicle Customization, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.SeasonType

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.SeasonType"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.fitOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, availableRegionsMap)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.g_currentVehicle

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

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.getCurrentVehicleAvailableRegionsMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.getItemPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.getItemSlotType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.isStyleEditedForCurrentVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfits, style)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.orderKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.as_setDefaultButtonEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.as_setItemsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.removeAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.setToDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.as_setHeaderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationEditedKitPopoverMeta.as_showClearMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.CustomizationEditedKitPopoverMeta.CustomizationEditedKitPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover.setToDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__getSeasonItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__makeItemDataVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__getBaseOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__setClearMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover.removeAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__setHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__getSeasonGroupVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.EditableStylePopover._EditableStylePopover__updateClearStyleButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover.C11nPopoverItemData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)