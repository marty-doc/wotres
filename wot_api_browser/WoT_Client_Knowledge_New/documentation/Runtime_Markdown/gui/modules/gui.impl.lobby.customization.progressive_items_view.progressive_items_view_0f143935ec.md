# gui.impl.lobby.customization.progressive_items_view.progressive_items_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.customization.progressive_items_view.progressive_items_view
- **Objects:** 278
- **Updated:** 2026-12-02 11:11:43

## Objects

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "BigWorld", 
    "CachedBlur", 
    "CustomizationTooltipContext", 
    "CustomizationType", 
    "GUI_SETTINGS", 
    "IAppLoader", 
    "ICustomizationService", 
    "IGuiLoader", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "ItemLevelInfoModel", 
    "ItemModel", 
    "ProgressiveItemsView", 
    "ProgressiveItemsViewModel", 
    "ProjectionDecalFormTags", 
    "R", 
    "URLMacros", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_PREVIEW_ICON_INNER_SIZE", 
    "_PREVIEW_ICON_INNER_SIZE_DEFAULT", 
    "_PREVIEW_ICON_SIZE", 
    "_logger", 
    "_ms", 
    "adisp_process", 
    "createTooltipData", 
    "dependency", 
    "g_currentVehicle", 
    "getProgressionItemStatusText", 
    "int2roman", 
    "isRendererPipelineDeferred", 
    "logging", 
    "showProgressiveItemsBrowserView", 
    "sound_web_api", 
    "ui_web_api", 
    "vehicles", 
    "webApiCollection"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur._CachedBlur__updateRects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.addRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.changeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.removeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationType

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Vehicle Customization, Damage and Destruction

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Vehicle Customization, Entities and Components

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getInProgress", 
    "getLevel", 
    "getLevelText", 
    "getProgressBlockType", 
    "getSelected", 
    "getTooltipId", 
    "getUnlocked", 
    "progressBlock", 
    "setIcon", 
    "setInProgress", 
    "setLevel", 
    "setLevelText", 
    "setSelected", 
    "setTooltipId", 
    "setUnlocked"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getLevelText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getProgressBlockType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.progressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setLevelText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "eachLevelInfo", 
    "getCurrentLevel", 
    "getEachLevelInfoType", 
    "getItemId", 
    "getItemType", 
    "getItemUserString", 
    "getMaxLevel", 
    "getScaleFactor", 
    "setCurrentLevel", 
    "setItemId", 
    "setItemType", 
    "setItemUserString", 
    "setMaxLevel", 
    "setScaleFactor"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.eachLevelInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getEachLevelInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getScaleFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setScaleFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_ProgressiveItemsView__appLoader", 
    "_ProgressiveItemsView__blur", 
    "_ProgressiveItemsView__c11nView", 
    "_ProgressiveItemsView__customizationService", 
    "_ProgressiveItemsView__getTooltipData", 
    "_ProgressiveItemsView__guiLoader", 
    "_ProgressiveItemsView__guiSettings", 
    "_ProgressiveItemsView__itemsCache", 
    "_ProgressiveItemsView__layoutID", 
    "_ProgressiveItemsView__lobbyContext", 
    "_ProgressiveItemsView__setEachLevelInfo", 
    "_ProgressiveItemsView__setItems", 
    "_ProgressiveItemsView__settingsCore", 
    "_ProgressiveItemsView__showVideo", 
    "_ProgressiveItemsView__urlMacros", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPossibleItemsForVehicle", 
    "_initialize", 
    "_itemsProgressData", 
    "_onLoaded", 
    "_onLoading", 
    "_onSelectItem", 
    "_possibleItems", 
    "_showVideoPage", 
    "_vehicle", 
    "createToolTip", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (intCD, tooltip, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__setEachLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__showVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._getPossibleItemsForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onSelectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._showVideoPage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getIsRendererPipelineDeferred", 
    "getItemToScroll", 
    "getProgressiveItemsType", 
    "getTankLevel", 
    "getTankName", 
    "getTankType", 
    "getTutorialType", 
    "onSelectItem", 
    "progressiveItems", 
    "setIsRendererPipelineDeferred", 
    "setItemToScroll", 
    "setTankLevel", 
    "setTankName", 
    "setTankType", 
    "tutorial"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getIsRendererPipelineDeferred

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getItemToScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getProgressiveItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTutorialType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.progressiveItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setIsRendererPipelineDeferred

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setItemToScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProjectionDecalFormTags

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.R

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

**Additional Topics:** XML and Game Configuration, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view._logger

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.g_currentVehicle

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.getProgressionItemStatusText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.isRendererPipelineDeferred

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.showProgressiveItemsBrowserView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.webApiCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*apiProviders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view - **IMPORTS** -> web.web_client_api.ui (Runtime module namespace reference)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._finalize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__setEachLevelInfo (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__setItems (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.update (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._showVideoPage (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._initialize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._getPossibleItemsForVehicle (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onSelectItem (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__showVideo (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankName (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getIsRendererPipelineDeferred (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTutorialType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setItemToScroll (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getProgressiveItemsType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.progressiveItems (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankName (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setIsRendererPipelineDeferred (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getItemToScroll (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.tutorial (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.parse (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.clear (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.hasMarcos (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros._replace (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getProgressBlockType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setSelected (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getTooltipId (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getLevelText (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setUnlocked (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getSelected (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setInProgress (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setTooltipId (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getUnlocked (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getInProgress (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.progressBlock (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setLevelText (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProjectionDecalFormTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view - **IMPORTS** -> web.web_client_api.sound (Runtime module namespace reference)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemId (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getEachLevelInfoType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemUserString (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemId (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.eachLevelInfo (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setMaxLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getMaxLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemUserString (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getScaleFactor (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setScaleFactor (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)