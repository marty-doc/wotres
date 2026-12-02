# gui.Scaleform.daapi.view.lobby.customization.filter_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.filter_popover
- **Objects:** 119
- **Updated:** 2026-12-02 11:01:13

## Objects

### gui.Scaleform.daapi.view.lobby.customization.filter_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/filter_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "CustomizationFilterButtons", 
    "CustomizationFilterLogger", 
    "CustomizationFiltersPopoverMeta", 
    "CustomizationTabs", 
    "CustomizationViewKeys", 
    "FilterPopover", 
    "FiltersPopoverVO", 
    "ICustomizationService", 
    "OrderedDict", 
    "PROJECTION_DECAL_TEXT_FORM_TAG", 
    "ProjectionDecalFormTags", 
    "R", 
    "Rarity", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "iteritems", 
    "logging", 
    "makeTooltip", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL_GROUPS", 
    "APPLIED", 
    "FANTASTICAL", 
    "GROUP_TEMPLATE", 
    "HISTORIC", 
    "IN_DEPOT", 
    "NON_HISTORIC", 
    "RARITY_TEMPLATE", 
    "RESET_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterButtons"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_CustomizationFilterLogger__ctx", 
    "_CustomizationFilterLogger__needToLogFilterClick", 
    "_CustomizationFilterLogger__service", 
    "onFilterClick", 
    "onGroupFilterClick", 
    "onPrimaryFilterClick", 
    "onRarityFilterClick", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger._CustomizationFilterLogger__needToLogFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onGroupFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onPrimaryFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onRarityFilterClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "as_enableDefBtnS", 
    "as_setDataS", 
    "changeGroup", 
    "onFilterChange", 
    "onFormChange", 
    "onRarityChange", 
    "setDefaultFilter", 
    "setHideOnAnotherVeh", 
    "setShowOnlyAcquired", 
    "setShowOnlyEditableStyles", 
    "setShowOnlyHistoric", 
    "setShowOnlyProgressionDecals"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.as_enableDefBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.changeGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onFilterChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onFormChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onRarityChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setDefaultFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setHideOnAnotherVeh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyAcquired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyEditableStyles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyHistoric

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyProgressionDecals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationTabs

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

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationViewKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ATTACHMENTS_VIDEO", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_HANGAR_3D_SCENE", 
    "CUSTOMIZATION_RARITY_REWARD_VIEW", 
    "EXTERIOR", 
    "HANGAR", 
    "VEHICLES_LIST", 
    "VEHICLE_CAROUSEL", 
    "VEHICLE_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationViewKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationViewKeys"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "PROJECTION_DECAL_IMAGE_FORM_TAG", 
    "_FilterPopover__createUpdateVO", 
    "_dispose", 
    "_populate", 
    "changeGroup", 
    "onFilterChange", 
    "onFormChange", 
    "onRarityChange", 
    "service", 
    "setDefaultFilter", 
    "setHideOnAnotherVeh", 
    "setShowOnlyAcquired", 
    "setShowOnlyApplied", 
    "setShowOnlyEditableStyles", 
    "setShowOnlyFantastical", 
    "setShowOnlyHistoric", 
    "setShowOnlyNonEditableStyles", 
    "setShowOnlyNonHistoric", 
    "setShowOnlyProgressionDecals", 
    "updateDefaultButton"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationFiltersPopoverMeta.CustomizationFiltersPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._FilterPopover__createUpdateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.changeGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onFilterChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onFormChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onRarityChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setDefaultFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setHideOnAnotherVeh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyAcquired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyEditableStyles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyFantastical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyHistoric

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyNonEditableStyles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyNonHistoric

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyProgressionDecals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.updateDefaultButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "additionalCheckBoxData", 
    "additionalEnabled", 
    "asDict", 
    "basicFilterType", 
    "btnDefault", 
    "btnDefaultTooltip", 
    "filterBtns", 
    "formsBtns", 
    "formsBtnsLbl", 
    "groupType", 
    "groupTypeSelectedIndex", 
    "lblAdditional", 
    "lblGroups", 
    "lblShowOnlyFilters", 
    "lblTitle", 
    "raritiesBtns", 
    "raritiesBtnsLbl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.ProjectionDecalFormTags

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

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.R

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

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.Rarity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover._logger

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

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.filter_popover.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FiltersPopoverVO.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterButtons - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterButtons._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.keys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.pop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.move_to_end (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.popitem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.iterkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.fromkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.setdefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.values (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.OrderedDict.itervalues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.Rarity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.CustomizationFiltersPopoverMeta.CustomizationFiltersPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onFormChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._FilterPopover__createUpdateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyNonHistoric (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyFantastical (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyProgressionDecals (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setDefaultFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyNonEditableStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyAcquired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onFilterChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.updateDefaultButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyEditableStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.onRarityChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.changeGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setShowOnlyHistoric (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.FilterPopover.setHideOnAnotherVeh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onFormChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyEditableStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onRarityChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.as_enableDefBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyHistoric (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.changeGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setDefaultFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyProgressionDecals (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setShowOnlyAcquired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.onFilterChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFiltersPopoverMeta.setHideOnAnotherVeh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onViewClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onGroupFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onRarityFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onPrimaryFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger.onViewOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationFilterLogger._CustomizationFilterLogger__needToLogFilterClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ProjectionDecalFormTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationViewKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationViewKeys - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.filter_popover.CustomizationViewKeys._member_type_ (Runtime class dictionary)