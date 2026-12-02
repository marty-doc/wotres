# gui.Scaleform.daapi.view.lobby.customization.main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.main_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:13

## Objects

### gui.Scaleform.daapi.view.lobby.customization.main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 112, 
  "attribute_names": [
    "AccountSettings", 
    "AnchorPositionData", 
    "ApplyArea", 
    "Area", 
    "BigWorld", 
    "BillPopoverButtons", 
    "C11N_ITEM_TYPE_MAP", 
    "C11N_SOUND_SPACE", 
    "C11nId", 
    "CAROUSEL_ARROWS_HINT_SHOWN_FIELD", 
    "CURRENCY_TO_SM_TYPE", 
    "CUSTOMIZATION_ALIASES", 
    "CUSTOMIZATION_CONSTS", 
    "CUSTOMIZATION_SECTION", 
    "Currency", 
    "CustomizationAnchorInitVO", 
    "CustomizationAnchorPositionVO", 
    "CustomizationAnchorsSetVO", 
    "CustomizationAnchorsStateVO", 
    "CustomizationMainViewLogger", 
    "CustomizationMainViewMeta", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "CustomizationType", 
    "CustomizationViewKeys", 
    "DialogPresets", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IAppLoader", 
    "ICustomizationService", 
    "IGuiLoader", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "IS_CUSTOMIZATION_INTRO_VIEWED", 
    "ISettingsCore", 
    "ITEM_PRICE_EMPTY", 
    "IViewLifecycleHandler", 
    "ItemTags", 
    "LobbySubView", 
    "MainView", 
    "Matrix", 
    "NotificationPriorityLevel", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "ResSimpleDialogBuilder", 
    "SEASONS_ORDER", 
    "SEASON_IDX_TO_TYPE", 
    "SEASON_TYPE_TO_IDX", 
    "SEASON_TYPE_TO_NAME", 
    "SM_TYPE", 
    "SOUNDS", 
    "SYSTEM_MESSAGES", 
    "SeasonType", 
    "SystemMessages", 
    "VEHICLE_CUSTOMIZATION", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewKeyDynamic", 
    "ViewLifecycleWatcher", 
    "Waiting", 
    "_ModalWindowsPopupHandler", 
    "_SeasonSoundAnimation", 
    "_VehicleSlotSelector", 
    "_WAITING_MESSAGE", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "adisp", 
    "appliedToFromSlotsIds", 
    "backport", 
    "buildCustomizationItemDataVO", 
    "checkSlotsFilling", 
    "chooseMode", 
    "containsVehicleBound", 
    "dependency", 
    "dialogs", 
    "events", 
    "findFirst", 
    "first", 
    "formatPrice", 
    "formatPurchaseItems", 
    "g_currentVehicle", 
    "g_tankActiveCamouflage", 
    "getEmptyRegions", 
    "getItemTypesAvailableForVehicle", 
    "getShowcaseUrl", 
    "getTotalPurchaseInfo", 
    "int2roman", 
    "isStatTrackerTabEnabled", 
    "logging", 
    "makeTooltip", 
    "namedtuple", 
    "showHangar", 
    "showOnboardingView", 
    "showProgressiveItemsView", 
    "showShop", 
    "text_styles", 
    "typing", 
    "vehicleHasSlot", 
    "viewitems", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.BillPopoverButtons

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

### gui.Scaleform.daapi.view.lobby.customization.main_view.CAROUSEL_ARROWS_HINT_SHOWN_FIELD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isCarouselsArrowsHintShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.main_view.CUSTOMIZATION_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FANTASTICAL_TYPE", 
    "HISTORICAL_TYPE", 
    "INNER_ENTRY_POINT_PROGRESSIVE", 
    "INNER_ENTRY_POINT_STATS_TRACKER", 
    "NON_HISTORICAL_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationAnchorPositionVO(zIndex, slotId)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "slotId", 
    "zIndex"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationAnchorPositionVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationAnchorPositionVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO.slotId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO.zIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationAnchorsSetVO(rendererList,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "rendererList"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Graphics and Rendering

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationAnchorsSetVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationAnchorsSetVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO.rendererList

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO"
}

**Additional Topics:** Graphics and Rendering

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationAnchorsStateVO(uid, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "uid", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationAnchorsStateVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationAnchorsStateVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO.uid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationViewKeys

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

### gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationViewKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationViewKeys"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader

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

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.LobbySubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 105, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MainView__applyItems", 
    "_MainView__checkPurchaseSuccess", 
    "_MainView__disableStyleInfoSound", 
    "_MainView__finishGrabMode", 
    "_MainView__getModifyMessage", 
    "_MainView__getProgressiveView", 
    "_MainView__getPurchaseMessage", 
    "_MainView__hasOpenedChildWindow", 
    "_MainView__initAnchorsPositions", 
    "_MainView__isGamefaceBuyViewOpened", 
    "_MainView__locateCameraOnAnchor", 
    "_MainView__onAnchorsStateChanged", 
    "_MainView__onBeforeModeChanged", 
    "_MainView__onCacheResync", 
    "_MainView__onChangesCanceled", 
    "_MainView__onCloseWindow", 
    "_MainView__onCustomizationClear", 
    "_MainView__onCustomizationClearLocked", 
    "_MainView__onEditModeEnabled", 
    "_MainView__onGetItemBackToHand", 
    "_MainView__onHideStyleInfo", 
    "_MainView__onItemLimitReached", 
    "_MainView__onItemSelected", 
    "_MainView__onItemSold", 
    "_MainView__onItemUnselected", 
    "_MainView__onItemsBought", 
    "_MainView__onItemsInstalled", 
    "_MainView__onItemsRemoved", 
    "_MainView__onModeChanged", 
    "_MainView__onProlongStyleRent", 
    "_MainView__onPropertySheetHidden", 
    "_MainView__onPropertySheetShown", 
    "_MainView__onRegionHighlighted", 
    "_MainView__onSeasonChanged", 
    "_MainView__onServerSettingChanged", 
    "_MainView__onSettingsChanged", 
    "_MainView__onShowStyleInfo", 
    "_MainView__onSlotSelected", 
    "_MainView__onSlotUnselected", 
    "_MainView__onSpaceCreateHandler", 
    "_MainView__onSpaceDestroyHandler", 
    "_MainView__onSpaceRefreshHandler", 
    "_MainView__onTabChanged", 
    "_MainView__onTurretAndGunRotated", 
    "_MainView__onVehicleChangeStarted", 
    "_MainView__onVehicleChanged", 
    "_MainView__onVehicleLoadFinished", 
    "_MainView__onVehicleLoadStarted", 
    "_MainView__onViewCreatedCallback", 
    "_MainView__onViewDestroyedCallback", 
    "_MainView__resetCustomizationCamera", 
    "_MainView__selectFirstVisibleTab", 
    "_MainView__selectSlot", 
    "_MainView__setAnchors", 
    "_MainView__setAnchorsInitData", 
    "_MainView__setHeaderInitData", 
    "_MainView__setNotificationCounters", 
    "_MainView__setPendingAnchors", 
    "_MainView__setSeasonData", 
    "_MainView__updateAnchorsData", 
    "_MainView__updateDnd", 
    "_MainView__updateInnerEntryPoints", 
    "_ZOOM_ON_EMBLEM", 
    "_ZOOM_ON_INSCRIPTION", 
    "_dispose", 
    "_getUpdatedAnchorsData", 
    "_invalidate", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "appLoader", 
    "applyItems", 
    "changeSeason", 
    "changeVisible", 
    "fadeOutAnchors", 
    "guiLoader", 
    "hangarSpace", 
    "itemsCache", 
    "lobbyContext", 
    "onAnchorsShown", 
    "onButtonPressed", 
    "onBuyConfirmed", 
    "onChangeSize", 
    "onCloseWindow", 
    "onDragAnchor", 
    "onEntryPointClick", 
    "onHoverAnchor", 
    "onLobbyClick", 
    "onPressEscBtn", 
    "onPressSelectNextItem", 
    "onReleaseItem", 
    "onRemoveSelectedItem", 
    "onSelectAnchor", 
    "onShopEntryPointClick", 
    "playCustomSound", 
    "propertiesSheetSet", 
    "resetC11nItemsNovelty", 
    "service", 
    "settingsCore", 
    "showBuyWindow", 
    "showQuestProgressionInfoWindow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.CustomizationMainViewMeta.CustomizationMainViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__checkPurchaseSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__disableStyleInfoSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__finishGrabMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__getModifyMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, originalOutfits, modifiedOutfits, isAutoRentChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__getProgressiveView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__getPurchaseMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cart, purchaseItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__hasOpenedChildWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__initAnchorsPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__isGamefaceBuyViewOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__locateCameraOnAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onAnchorsStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changedStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onBeforeModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onChangesCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onCloseWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onCustomizationClear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onCustomizationClearLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onEditModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onGetItemBackToHand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onHideStyleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemLimitReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemSold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemUnselected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemsBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, slotId, season, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemsRemoved

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modeId, prevModeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onProlongStyleRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onPropertySheetHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onPropertySheetShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onRegionHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, regionIdx, highlightingType, highlightingResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSeasonChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onShowStyleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSlotSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSlotUnselected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isResetCamera)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSpaceCreateHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSpaceDestroyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSpaceRefreshHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onTabChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onTurretAndGunRotated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onVehicleLoadFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onVehicleLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onViewCreatedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onViewDestroyedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__resetCustomizationCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__selectFirstVisibleTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchors)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setAnchorsInitData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setHeaderInitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setNotificationCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setPendingAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__updateAnchorsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__updateDnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__updateInnerEntryPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._getUpdatedAnchorsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.applyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.changeSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonIdx, needToKeepSelect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.changeVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.fadeOutAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onAnchorsShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchors)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onButtonPressed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onBuyConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOk)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onChangeSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onCloseWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onDragAnchor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, slotID, regionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onHoverAnchor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, slotID, regionID, hover)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onLobbyClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onPressEscBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onPressSelectNextItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onReleaseItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onRemoveSelectedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onSelectAnchor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, slotID, regionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onShopEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.playCustomSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.propertiesSheetSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sheet, width, height, crnterX, centerY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.resetC11nItemsNovelty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.showBuyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.showQuestProgressionInfoWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.MainView"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.NotificationPriorityLevel"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ResSimpleDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setMessagesAndButtons"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.SimpleDialogBuilder"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.ResSimpleDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.ResSimpleDialogBuilder"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION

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

### gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getElementBonusDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSeasonSelectedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSheetSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSheetVehPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, elementType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getShortBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.main_view._logger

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

### gui.Scaleform.daapi.view.lobby.customization.main_view.appliedToFromSlotsIds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotsIds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.checkSlotsFilling

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.isStatTrackerTabEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.main_view.showProgressiveItemsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemIntCD=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.preMultiply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.perspectiveProjection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.set (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.applyVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setElement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.applyToAxis (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.postMultiply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.lookAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.invertOrthonormal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.pitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.translation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.yaw (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setRotateY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setRotateX (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setTranslate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setRotateZ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.applyToOrigin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.orthogonalProjection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.applyV4Point (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.getElement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setRotateYPR (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.roll (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.invert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.determinant (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setZero (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.applyPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.isMirrored (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Matrix.setIdentity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CUSTOMIZATION_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO.rendererList (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsSetVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ResSimpleDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.SimpleDialogBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ResSimpleDialogBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ResSimpleDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.BillPopoverButtons - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO.slotId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO.zIndex (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorPositionVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **INHERITS** -> gui.Scaleform.daapi.view.meta.CustomizationMainViewMeta.CustomizationMainViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onLobbyClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.showBuyWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.propertiesSheetSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemsInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onGetItemBackToHand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onDragAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__getPurchaseMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemsRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onButtonPressed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._getUpdatedAnchorsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.changeVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.fadeOutAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setHeaderInitData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onEditModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onVehicleLoadStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onChangeSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSeasonChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.resetC11nItemsNovelty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSpaceDestroyHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSpaceRefreshHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__locateCameraOnAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__finishGrabMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__selectFirstVisibleTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__isGamefaceBuyViewOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__hasOpenedChildWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemsBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.playCustomSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setNotificationCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__disableStyleInfoSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onViewDestroyedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onCloseWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onChangesCanceled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onShowStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onVehicleLoadFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onRemoveSelectedItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__initAnchorsPositions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onPressSelectNextItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onProlongStyleRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setAnchorsInitData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onPropertySheetShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onAnchorsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onTabChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__updateAnchorsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSlotSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onPressEscBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSpaceCreateHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onAnchorsStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onHideStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__getProgressiveView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onRegionHighlighted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onCloseWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onTurretAndGunRotated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onSlotUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__updateDnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__resetCustomizationCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemSold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.changeSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onSelectAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onCustomizationClear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onShopEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onBeforeModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onHoverAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onBuyConfirmed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onCustomizationClearLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onViewCreatedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onItemLimitReached (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.onReleaseItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__getModifyMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__updateInnerEntryPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__checkPurchaseSuccess (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__setPendingAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView._MainView__onPropertySheetHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.MainView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.MainView.showQuestProgressionInfoWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationViewKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationViewKeys - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationViewKeys._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO.uid (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO.value (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorsStateVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ItemTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewLogger.onAnchorClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view._ModalWindowsPopupHandler - **INHERITS** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view._ModalWindowsPopupHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view._ModalWindowsPopupHandler.onViewCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view._ModalWindowsPopupHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view._ModalWindowsPopupHandler.onViewWithKeyCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view._ModalWindowsPopupHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view._ModalWindowsPopupHandler.onViewDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.rollback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.snapshort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.isSuspended (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_onRegionHighlightedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.fadeOutAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onLobbyClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onAnchorsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.propertiesSheetSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onDragAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onPressEscBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onShopEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onButtonPressed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_setSeasonsBarDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onReleaseItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.showBuyWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_showCarouselsArrowsNotificationS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_setAnchorInitS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_releaseItemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_enableDNDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.resetC11nItemsNovelty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.changeSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onSelectAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_updateSelectedRegionsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onRemoveSelectedItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_setHeaderDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_setAnchorsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_selectSeasonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onHoverAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.playCustomSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_updateInnerEntriesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_setAnchorsStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_updateAnchorDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onCloseWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.showQuestProgressionInfoWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_setNotificationCountersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.onPressSelectNextItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_attachToCursorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationMainViewMeta.as_reselectS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher._ViewLifecycleWatcher__subscribeOnViewEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher.monitoredViewKeys (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher._ViewLifecycleWatcher__unsubscribeFromViewEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewDisposed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewKeyDynamic - **INHERITS** -> gui.Scaleform.framework.entities.View.ViewKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.DialogPresets - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.DialogPresets - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.DialogPresets._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorInitVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorInitVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorInitVO.typeRegions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorInitVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorInitVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorInitVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorInitVO.anchorUpdateVOs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorInitVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorInitVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorInitVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.CustomizationAnchorInitVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view._SeasonSoundAnimation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view._SeasonSoundAnimation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view._SeasonSoundAnimation.setFilledSeasonSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.CUSTOMIZATION_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler.onViewDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler.onViewAlreadyCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler.onViewLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler.onViewCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler.monitoredViewKeys (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler.onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IViewLifecycleHandler.onViewAlreadyLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.main_view._VehicleSlotSelector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view._VehicleSlotSelector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view._VehicleSlotSelector.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view._VehicleSlotSelector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view._VehicleSlotSelector.unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view._VehicleSlotSelector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view._VehicleSlotSelector.unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view._VehicleSlotSelector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view._VehicleSlotSelector.selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.Event - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.Event.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData.slotId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData.angleToCamera (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.AnchorPositionData.clipSpacePos (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.main_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.main_view.ApplyArea - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.main_view.ApplyArea.getAppliedCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.main_view - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)