# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression
- **Objects:** 152
- **Updated:** 2026-12-02 11:02:30

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BattlePassEvent", 
    "EVENT_BUS_SCOPE", 
    "ICustomizationService", 
    "IHangarSpace", 
    "ProgressionStylesBuyingPanelModel", 
    "ProgressionStylesBuyingPanelView", 
    "R", 
    "SwitcherType", 
    "VehiclePreviewBottomPanelStyleProgression", 
    "VehiclePreviewBottomPanelStyleProgressionMeta", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "g_eventBus"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.BattlePassEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AWARD_VIEW_CLOSE", 
    "BUYING_THINGS", 
    "ON_FINISH_BATTLE_PASS_PURCHASE", 
    "ON_PAUSE", 
    "ON_PREVIEW_PROGRESSION_STYLE_CLOSE", 
    "ON_PURCHASE_LEVELS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getCurrentLevel", 
    "getIsBulletsBeforeCurrentDisabled", 
    "getIsReady", 
    "getNumberOfBullets", 
    "getSelectedLevel", 
    "getStyleID", 
    "getSwitcherType", 
    "onChange", 
    "setCurrentLevel", 
    "setIsBulletsBeforeCurrentDisabled", 
    "setIsReady", 
    "setNumberOfBullets", 
    "setSelectedLevel", 
    "setStyleID", 
    "setSwitcherType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getIsBulletsBeforeCurrentDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getNumberOfBullets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getSwitcherType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setIsBulletsBeforeCurrentDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setNumberOfBullets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setSwitcherType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_ProgressionStylesBuyingPanelView__availableLevel", 
    "_ProgressionStylesBuyingPanelView__ctx", 
    "_ProgressionStylesBuyingPanelView__customizationService", 
    "_ProgressionStylesBuyingPanelView__hangarSpace", 
    "_ProgressionStylesBuyingPanelView__onChange", 
    "_ProgressionStylesBuyingPanelView__onVehicleChangeStarted", 
    "_ProgressionStylesBuyingPanelView__onVehicleChanged", 
    "_ProgressionStylesBuyingPanelView__onVehicleLoadFinished", 
    "_ProgressionStylesBuyingPanelView__onVehicleLoadStarted", 
    "_ProgressionStylesBuyingPanelView__styleLevel", 
    "_ProgressionStylesBuyingPanelView__unsubscribeEntity", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "setAvailableLevel", 
    "setCtx", 
    "setStyleLevel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleLoadFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__unsubscribeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setAvailableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, availableLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.R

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.SwitcherType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DIGITAL", 
    "TEXT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.SwitcherType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.SwitcherType"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_makeInjectView", 
    "setAvailableLevel", 
    "setBackAlias", 
    "setBackCallback", 
    "setCtx", 
    "setStyleLevel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelStyleProgressionMeta.VehiclePreviewBottomPanelStyleProgressionMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setAvailableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, availableLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setBackAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setBackCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgressionMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.g_currentPreviewVehicle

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

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.BattlePassEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getNumberOfBullets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getIsBulletsBeforeCurrentDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getStyleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setSelectedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setNumberOfBullets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setIsBulletsBeforeCurrentDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setStyleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setSwitcherType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getSwitcherType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getIsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setIsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getSelectedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleLoadFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__unsubscribeEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setAvailableLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleLoadStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._onLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createPopOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.layoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.flags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.proxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.model (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgressionMeta - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.SwitcherType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.SwitcherType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.SwitcherType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelStyleProgressionMeta.VehiclePreviewBottomPanelStyleProgressionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setAvailableLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setBackCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setBackAlias (Runtime class dictionary)